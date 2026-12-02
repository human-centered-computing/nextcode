package org.hcc.nextorg;

import java.time.Instant;
import java.util.*;
import org.junit.jupiter.api.Test;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.server.ResponseStatusException;
import static org.junit.jupiter.api.Assertions.*;

class OrgAuthorizationTests {
    private final OrgAuthorization policy = new OrgAuthorization();
    private final UUID institution = UUID.randomUUID();
    private Jwt identity(List<String> roles, Object scope) {
        var builder = Jwt.withTokenValue("test").header("alg", "RS256").subject("operator")
            .issuedAt(Instant.now()).expiresAt(Instant.now().plusSeconds(300))
            .claim("realm_access", Map.of("roles", roles));
        if (scope != null) builder.claim("institution_id", scope);
        return builder.build();
    }
    @Test void everyOperationRequiresItsOwnPermission() {
        for (String action : List.of("view", "create", "update", "deactivate", "delete", "routing.read")) {
            Jwt token = identity(List.of("nextorg." + action), institution.toString());
            assertDoesNotThrow(() -> policy.require(token, action, institution));
            for (String other : List.of("view", "create", "update", "deactivate", "delete", "routing.read")) {
                if (!other.equals(action)) assertThrows(ResponseStatusException.class, () -> policy.require(token, other, institution));
            }
        }
    }
    @Test void administratorAliasesDoNotGrantOperations() {
        assertThrows(ResponseStatusException.class, () -> policy.require(identity(List.of("nextlife.admin", "admin"), institution.toString()), "delete", institution));
    }
    @Test void permissionDoesNotGrantAnotherInstitution() {
        assertThrows(ResponseStatusException.class, () -> policy.require(identity(List.of("nextorg.view"), UUID.randomUUID().toString()), "view", institution));
    }
    @Test void missingScopeIsDenied() {
        assertThrows(ResponseStatusException.class, () -> policy.require(identity(List.of("nextorg.view"), null), "view", institution));
    }
    @Test void globalScopeStillRequiresOperation() {
        assertDoesNotThrow(() -> policy.require(identity(List.of("nextorg.global", "nextorg.view"), null), "view", institution));
        assertThrows(ResponseStatusException.class, () -> policy.require(identity(List.of("nextorg.global"), null), "delete", institution));
    }
    @Test void institutionListIsSupported() {
        Jwt token = Jwt.withTokenValue("test").header("alg", "RS256").subject("operator")
            .claim("realm_access", Map.of("roles", List.of("nextorg.view")))
            .claim("institution_ids", List.of(institution.toString())).build();
        assertDoesNotThrow(() -> policy.require(token, "view", institution));
    }
}
