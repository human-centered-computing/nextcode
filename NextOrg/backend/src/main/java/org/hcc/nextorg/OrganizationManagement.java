package org.hcc.nextorg;

import jakarta.validation.constraints.*;
import java.time.Instant;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

@Service
@Transactional
class OrganizationManagement {
    record InstitutionInput(@NotBlank @Size(max=100) String key, @NotBlank @Size(max=200) String name,
                            @NotBlank @Size(max=253) String domain, @Size(max=1000) String website) { }
    record UnitInput(@NotBlank @Size(max=200) String name, @Size(max=100) String parentId,
                     @Pattern(regexp="ACADEMIC|ADMINISTRATIVE|PROGRAMS") @NotNull String category,
                     @Pattern(regexp="UNIT|PROGRAM|CATEGORY") @NotNull String kind,
                     boolean selectable, @Size(max=1000) String sourceUrl) { }
    record InstitutionView(UUID id,String key,String name,String domain,String website,boolean active,long version) { }
    record UnitView(String id,UUID institutionId,String name,String parentId,String category,String kind,
                    boolean selectable,String sourceUrl,boolean active,long version) { }
    private final InstitutionRepository institutions;
    private final UnitRepository units;
    private final ChangeRepository changes;
    private final OrgAuthorization authorization;
    OrganizationManagement(InstitutionRepository institutions,UnitRepository units,ChangeRepository changes,OrgAuthorization authorization) {
        this.institutions=institutions;this.units=units;this.changes=changes;this.authorization=authorization;
    }
    @Transactional(readOnly=true)
    List<InstitutionView> institutions(Jwt actor) {
        if(!authorization.hasRole(actor,"nextorg.view"))throw new ResponseStatusException(HttpStatus.FORBIDDEN);
        return institutions.findAll().stream().filter(value->{
            try {authorization.require(actor,"view",value.id);return true;}
            catch(ResponseStatusException denied) {return false;}
        }).map(OrganizationManagement::view).toList();
    }
    @Transactional(readOnly=true)
    InstitutionView institution(Jwt actor,UUID id) { authorization.require(actor,"view",id);return view(institution(id)); }
    @Transactional(readOnly=true)
    List<UnitView> units(Jwt actor,UUID id) {
        authorization.require(actor,"view",id);institution(id);
        return units.findByInstitutionIdOrderBySortOrderAscIdAsc(id).stream().map(OrganizationManagement::view).toList();
    }
    InstitutionView createInstitution(Jwt actor,UUID id,InstitutionInput input) {
        authorization.require(actor,"create",id);
        if(institutions.existsById(id)) conflict();
        Institution value=new Institution();value.id=id;value.createdAt=Instant.now();value.active=true;
        apply(value,input);institutions.saveAndFlush(value);audit(actor,id,id.toString(),"INSTITUTION","CREATE",value.version);return view(value);
    }
    InstitutionView updateInstitution(Jwt actor,UUID id,long version,InstitutionInput input) {
        authorization.require(actor,"update",id);Institution value=institution(id);version(value.version,version);
        apply(value,input);institutions.flush();audit(actor,id,id.toString(),"INSTITUTION","UPDATE",value.version);return view(value);
    }
    InstitutionView institutionState(Jwt actor,UUID id,long version,boolean active) {
        authorization.require(actor,"deactivate",id);Institution value=institution(id);version(value.version,version);
        value.active=active;value.manualOverride=true;value.updatedAt=Instant.now();institutions.flush();
        audit(actor,id,id.toString(),"INSTITUTION",active?"ACTIVATE":"DEACTIVATE",value.version);return view(value);
    }
    void deleteInstitution(Jwt actor,UUID id,long version) {
        authorization.require(actor,"delete",id);Institution value=institution(id);version(value.version,version);
        if(value.active||units.existsByInstitutionId(id)) conflict();
        audit(actor,id,id.toString(),"INSTITUTION","DELETE",value.version);institutions.delete(value);institutions.flush();
    }
    UnitView createUnit(Jwt actor,UUID institutionId,UnitInput input) {
        authorization.require(actor,"create",institutionId);institution(institutionId);
        OrgUnit value=new OrgUnit();value.id=UUID.randomUUID().toString();value.institutionId=institutionId;
        value.active=true;value.createdAt=Instant.now();apply(value,input);units.saveAndFlush(value);
        audit(actor,institutionId,value.id,"UNIT","CREATE",value.version);return view(value);
    }
    UnitView updateUnit(Jwt actor,UUID institutionId,String id,long version,UnitInput input) {
        authorization.require(actor,"update",institutionId);OrgUnit value=unit(institutionId,id);version(value.version,version);
        apply(value,input);units.flush();audit(actor,institutionId,id,"UNIT","UPDATE",value.version);return view(value);
    }
    UnitView unitState(Jwt actor,UUID institutionId,String id,long version,boolean active) {
        authorization.require(actor,"deactivate",institutionId);OrgUnit value=unit(institutionId,id);version(value.version,version);
        value.active=active;value.manualOverride=true;value.updatedAt=Instant.now();units.flush();
        audit(actor,institutionId,id,"UNIT",active?"ACTIVATE":"DEACTIVATE",value.version);return view(value);
    }
    void deleteUnit(Jwt actor,UUID institutionId,String id,long version) {
        authorization.require(actor,"delete",institutionId);OrgUnit value=unit(institutionId,id);version(value.version,version);
        if(value.active||units.existsByInstitutionIdAndParentId(institutionId,id)) conflict();
        audit(actor,institutionId,id,"UNIT","DELETE",value.version);units.delete(value);units.flush();
    }
    private Institution institution(UUID id) { return institutions.findById(id).orElseThrow(()->new ResponseStatusException(HttpStatus.NOT_FOUND)); }
    private OrgUnit unit(UUID institutionId,String id) {
        return units.findById(id).filter(u->u.institutionId.equals(institutionId)).orElseThrow(()->new ResponseStatusException(HttpStatus.NOT_FOUND));
    }
    private void apply(Institution value,InstitutionInput input) {
        value.key=input.key();value.name=input.name();value.domain=input.domain();value.website=input.website();
        value.manualOverride=true;value.updatedAt=Instant.now();
    }
    private void apply(OrgUnit value,UnitInput input) {
        if(input.selectable()&&"CATEGORY".equals(input.kind())) throw new ResponseStatusException(HttpStatus.BAD_REQUEST);
        Set<String> seen=new HashSet<>();seen.add(value.id);String parent=input.parentId();
        while(parent!=null) {
            if(!seen.add(parent)) throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Cyclic hierarchy");
            parent=unit(value.institutionId,parent).parentId;
        }
        value.name=input.name();value.parentId=input.parentId();value.category=input.category();value.kind=input.kind();
        value.selectable=input.selectable();value.sourceUrl=input.sourceUrl();value.manualOverride=true;value.updatedAt=Instant.now();
    }
    private void audit(Jwt actor,UUID institution,String id,String type,String operation,long version) {
        OrgChange change=new OrgChange();change.id=UUID.randomUUID();change.institutionId=institution;change.entityId=id;
        change.entityType=type;change.operation=operation;change.actor=actor.getSubject();change.version=version;change.occurredAt=Instant.now();changes.save(change);
    }
    private static void version(long actual,long expected) { if(actual!=expected) conflict(); }
    private static void conflict() { throw new ResponseStatusException(HttpStatus.CONFLICT,"Record changed, active, or has dependent records"); }
    private static InstitutionView view(Institution v) { return new InstitutionView(v.id,v.key,v.name,v.domain,v.website,v.active,v.version); }
    private static UnitView view(OrgUnit v) {return new UnitView(v.id,v.institutionId,v.name,v.parentId,v.category,v.kind,v.selectable,v.sourceUrl,v.active,v.version);}
}
