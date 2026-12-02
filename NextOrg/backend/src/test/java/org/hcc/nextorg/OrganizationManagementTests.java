package org.hcc.nextorg;

import java.util.*;
import org.junit.jupiter.api.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.orm.jpa.DataJpaTest;
import org.springframework.context.annotation.Import;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.server.ResponseStatusException;
import static org.junit.jupiter.api.Assertions.*;

@DataJpaTest(properties={"spring.datasource.url=jdbc:h2:mem:management;MODE=PostgreSQL;DB_CLOSE_DELAY=-1", "spring.datasource.username=sa", "spring.datasource.password=", "spring.jpa.hibernate.ddl-auto=validate"})
@Import({OrganizationManagement.class,OrgAuthorization.class})
class OrganizationManagementTests {
    @Autowired OrganizationManagement service;
    @Autowired ChangeRepository changes;
    UUID scope=UUID.randomUUID();
    Jwt actor(String... roles) {
        return Jwt.withTokenValue("test").header("alg","RS256").subject("synthetic-operator")
            .claim("institution_id",scope.toString()).claim("realm_access",Map.of("roles",List.of(roles))).build();
    }
    Jwt admin() {return actor("nextorg.view","nextorg.create","nextorg.update","nextorg.deactivate","nextorg.delete");}
    OrganizationManagement.UnitInput input(String name,String parent) {return new OrganizationManagement.UnitInput(name,parent,"ACADEMIC","UNIT",true,null);}
    @BeforeEach void seed() {service.createInstitution(admin(),scope,new OrganizationManagement.InstitutionInput("synthetic", "Synthetic institution","example.invalid",null));}
    @Test void lifecycleRequiresDeactivationAndKeepsAudit() {
        var unit=service.createUnit(admin(),scope,input("Test unit",null));
        assertThrows(ResponseStatusException.class,()->service.deleteUnit(admin(),scope,unit.id(),unit.version()));
        var passive=service.unitState(admin(),scope,unit.id(),unit.version(),false);
        assertFalse(passive.active());service.deleteUnit(admin(),scope,unit.id(),passive.version());
        assertTrue(service.units(admin(),scope).isEmpty());assertEquals(4,changes.count());
    }
    @Test void passiveParentCannotBeDeletedWithChildren() {
        var parent=service.createUnit(admin(),scope,input("Parent",null));
        service.createUnit(admin(),scope,input("Child",parent.id()));
        var passive=service.unitState(admin(),scope,parent.id(),parent.version(),false);
        assertThrows(ResponseStatusException.class,()->service.deleteUnit(admin(),scope,parent.id(),passive.version()));
    }
    @Test void staleUpdatesAndCyclesAreRejected() {
        var first=service.createUnit(admin(),scope,input("Parent",null));
        var child=service.createUnit(admin(),scope,input("Child",first.id()));
        assertThrows(ResponseStatusException.class,()->service.updateUnit(admin(),scope,first.id(),first.version(),input("Cycle",child.id())));
        service.updateUnit(admin(),scope,first.id(),first.version(),input("Updated",null));
        assertThrows(ResponseStatusException.class,()->service.updateUnit(admin(),scope,first.id(),first.version(),input("Stale",null)));
    }
    @Test void readPermissionCannotMutateOrReadOtherInstitution() {
        Jwt reader=actor("nextorg.view");assertTrue(service.units(reader,scope).isEmpty());
        assertThrows(ResponseStatusException.class,()->service.createUnit(reader,scope,input("Forbidden",null)));
        assertThrows(ResponseStatusException.class,()->service.units(reader,UUID.randomUUID()));
    }
}
