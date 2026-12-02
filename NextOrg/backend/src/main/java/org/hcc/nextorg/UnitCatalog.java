package org.hcc.nextorg;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import java.nio.file.Path;
import java.nio.file.Files;
import java.util.*;

@Service
class UnitCatalog {
    record Unit(String id,String name,String parentId,boolean active,boolean selectable,String category,String kind,String sourceUrl) { }
    record Catalog(int schemaVersion,String institutionId,List<Unit> units) { }
    record Directory(String institutionId,List<Unit> units) { }
    private Directory directory;
    private java.util.function.Function<UUID,Directory> scoped;
    private UUID defaultScope;
    @org.springframework.beans.factory.annotation.Autowired
    UnitCatalog(@Value("${nextorg.catalog-path}") String file,@Value("${nextorg.institution-id}") String institution,
                InstitutionRepository institutions,UnitRepository units,ChangeRepository changes,
                org.springframework.transaction.PlatformTransactionManager manager) throws Exception {
        var mapper=new ObjectMapper();var path=Path.of(file);
        if(Files.size(path)>1_048_576)throw new IllegalArgumentException("Institution catalog too large");
        var root=mapper.readTree(path.toFile());
        if(root.path("schemaVersion").asInt()!=2)throw new IllegalArgumentException("Schema 2 institution catalog required");
        UUID scope=UUID.fromString(institution);
        var seed=mapper.treeToValue(root,Seed.class);
        Map<UUID,SeedInstitution> scopeMap=new LinkedHashMap<>();
        for(var row:seed.institutions()) {
            if(row.id()==null||row.name()==null||row.name().isBlank()||row.name().length()>200||row.key()==null||row.key().isBlank()||row.domain()==null||scopeMap.putIfAbsent(row.id(),row)!=null)
                throw new IllegalArgumentException("Invalid institution seed");
        }
        if(!scopeMap.containsKey(scope))throw new IllegalArgumentException("Configured institution missing");
        for(UUID id:scopeMap.keySet()) {
            var selected=seed.units().stream().filter(u->id.equals(u.institutionId())).map(SeedUnit::unit).toList();
            new UnitCatalog(new Catalog(1,id.toString(),selected),id.toString());
        }
        for(var row:seed.units())if(!scopeMap.containsKey(row.institutionId()))throw new IllegalArgumentException("Unknown institution");
        new org.springframework.transaction.support.TransactionTemplate(manager).executeWithoutResult(status->{
            var now=java.time.Instant.now();
            for(var row:seed.institutions()) {
                if(institutions.existsById(row.id())||changes.existsByEntityIdAndEntityTypeAndOperation(row.id().toString(),"INSTITUTION","DELETE"))continue;
                Institution value=new Institution();value.id=row.id();value.key=row.key();value.name=row.name();value.domain=row.domain();value.website=row.website();value.active=row.active();value.createdAt=now;value.updatedAt=now;institutions.saveAndFlush(value);
            }
            List<SeedUnit> pending=new ArrayList<>(seed.units());
            while(!pending.isEmpty()) {
                int before=pending.size();
                for(var iterator=pending.iterator();iterator.hasNext();) {
                    var row=iterator.next();
                    if(units.existsById(row.id())||changes.existsByEntityIdAndEntityTypeAndOperation(row.id(),"UNIT","DELETE")||!institutions.existsById(row.institutionId())) {iterator.remove();continue;}
                    if(row.parentId()!=null&&!units.existsById(row.parentId())) {
                        if(changes.existsByEntityIdAndEntityTypeAndOperation(row.parentId(),"UNIT","DELETE")) {iterator.remove();continue;}
                        continue;
                    }
                    OrgUnit value=new OrgUnit();value.id=row.id();value.institutionId=row.institutionId();value.parentId=row.parentId();value.name=row.name();value.category=row.category();value.kind=row.kind();value.sourceUrl=row.sourceUrl();value.active=row.active();value.selectable=row.selectable();value.sortOrder=seed.units().indexOf(row);value.createdAt=now;value.updatedAt=now;units.saveAndFlush(value);iterator.remove();
                }
                if(before==pending.size())throw new IllegalArgumentException("Unresolved directory parents");
            }
        });
        defaultScope=scope;
        scoped=target->{
            var owner=institutions.findById(target).orElse(null);
            if(owner==null||!owner.active)return new Directory(target.toString(),List.of());
            var rows=units.findByInstitutionIdOrderBySortOrderAscIdAsc(target).stream().map(v->new Unit(v.id,v.name,v.parentId,v.active,v.selectable,v.category,v.kind,v.sourceUrl)).toList();
            return new UnitCatalog(new Catalog(1,target.toString(),rows),target.toString()).directory();
        };
    }
    record Seed(int schemaVersion,List<SeedInstitution> institutions,List<SeedUnit> units) { }
    record SeedInstitution(UUID id,String key,String name,String domain,String website,boolean active) { }
    record SeedUnit(String id,UUID institutionId,String name,String parentId,boolean active,boolean selectable,String category,String kind,String sourceUrl) {
        Unit unit(){return new Unit(id,name,parentId,active,selectable,category,kind,sourceUrl);}
    }
    private static Catalog read(String file) throws Exception {
        if(Files.size(Path.of(file))>1_048_576)throw new IllegalArgumentException("Institution catalog too large");
        return new ObjectMapper().readValue(Path.of(file).toFile(),Catalog.class);
    }
    UnitCatalog(Catalog catalog,String expectedInstitution) {
        if(catalog.schemaVersion()!=1||!expectedInstitution.equals(catalog.institutionId())||catalog.units()==null||catalog.units().size()>10000)
            throw new IllegalArgumentException("Institution catalog scope or version invalid");
        Map<String,Unit> nodes=new LinkedHashMap<>();
        for(Unit unit:catalog.units()) {
            if(unit.id()==null||!unit.id().matches("[A-Za-z0-9][A-Za-z0-9._:-]{0,99}")||unit.name()==null||unit.name().isBlank()||unit.name().length()>200||
                unit.category()==null||unit.kind()==null||!Set.of("UNIT","PROGRAM","CATEGORY","ORGANIZATION").contains(unit.kind())||
                (unit.selectable()&&!Set.of("UNIT","PROGRAM").contains(unit.kind()))||nodes.putIfAbsent(unit.id(),unit)!=null)
                throw new IllegalArgumentException("Invalid or duplicate institution directory entry");
        }
        for(Unit unit:nodes.values()) {
            Set<String> seen=new HashSet<>();Unit current=unit;
            while(current!=null) {
                if(!seen.add(current.id()))throw new IllegalArgumentException("Institution directory contains a cycle");
                if(current.parentId()==null)break;
                current=nodes.get(current.parentId());if(current==null)throw new IllegalArgumentException("Institution directory parent missing");
            }
        }
        var active=nodes.values().stream().filter(unit -> {
            Unit current=unit;
            while(current!=null) {if(!current.active())return false;current=current.parentId()==null?null:nodes.get(current.parentId());}
            return true;
        }).toList();
        directory=new Directory(catalog.institutionId(),List.copyOf(active));
    }
    Directory directory() {return scoped==null?directory:scoped.apply(defaultScope);}
    Directory directory(UUID institution) {
        if(scoped!=null)return scoped.apply(institution);
        if(directory.institutionId().equals(institution.toString()))return directory;
        throw new org.springframework.web.server.ResponseStatusException(org.springframework.http.HttpStatus.NOT_FOUND);
    }
    Optional<Unit> unit(String id) {return directory().units().stream().filter(u -> u.id().equals(id)).findFirst();}
}
