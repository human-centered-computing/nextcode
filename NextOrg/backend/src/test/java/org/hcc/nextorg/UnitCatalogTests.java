package org.hcc.nextorg;
import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;
class UnitCatalogTests {
    UnitCatalog.Unit unit(String id,String parent,boolean active) {return new UnitCatalog.Unit(id,id,parent,active,true,"ACADEMIC","UNIT","https://example.invalid/");}
    @Test void keepsHierarchyAndScopesInstitution() {
        var catalog=new UnitCatalog.Catalog(1,"demo",List.of(unit("parent",null,true),unit("child","parent",true)));
        assertEquals(2,new UnitCatalog(catalog,"demo").directory().units().size());
        assertThrows(IllegalArgumentException.class,()->new UnitCatalog(catalog,"other"));
    }
    @Test void rejectsDuplicateMissingAndCyclicParents() {
        assertThrows(IllegalArgumentException.class,()->new UnitCatalog(new UnitCatalog.Catalog(1,"demo",List.of(unit("same",null,true),unit("same",null,true))),"demo"));
        assertThrows(IllegalArgumentException.class,()->new UnitCatalog(new UnitCatalog.Catalog(1,"demo",List.of(unit("child","missing",true))),"demo"));
        assertThrows(IllegalArgumentException.class,()->new UnitCatalog(new UnitCatalog.Catalog(1,"demo",List.of(unit("one","two",true),unit("two","one",true))),"demo"));
    }
    @Test void hidesInactiveBranchesAndDoesNotPromoteChildren() {
        var catalog=new UnitCatalog(new UnitCatalog.Catalog(1,"demo",List.of(unit("parent",null,false),unit("child","parent",true))),"demo");
        assertTrue(catalog.directory().units().isEmpty());
    }
}
