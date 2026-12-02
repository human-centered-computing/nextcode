package org.hcc.nextorg;

import java.util.Collection;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import org.springframework.http.HttpStatus;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.stereotype.Component;
import org.springframework.web.server.ResponseStatusException;

/** Permissions and institution scope come only from a verified NextID token. */
@Component
class OrgAuthorization {
    private static final Set<String> OPERATIONS = Set.of("view", "create", "update", "deactivate", "delete", "routing.read");

    void require(Jwt identity, String operation, UUID institutionId) {
        require(identity, operation, institutionId.toString());
    }

    void require(Jwt identity, String operation, String institutionId) {
        if (!OPERATIONS.contains(operation) || !hasRole(identity, "nextorg." + operation)) denied();
        if (!hasRole(identity, "nextorg.global") && !inInstitution(identity, institutionId)) denied();
    }

    boolean hasRole(Jwt identity, String role) {
        if (identity == null) return false;
        Object realm = identity.getClaims().get("realm_access");
        if (!(realm instanceof Map<?, ?> access)) return false;
        Object roles = access.get("roles");
        return roles instanceof Collection<?> values && values.contains(role);
    }

    private boolean inInstitution(Jwt identity, String institution) {
        if (institution.equals(identity.getClaims().get("institution_id"))) return true;
        Object scopes = identity.getClaims().get("institution_ids");
        return scopes instanceof Collection<?> values && values.contains(institution);
    }

    private static void denied() {
        throw new ResponseStatusException(HttpStatus.FORBIDDEN, "Institution operation is not permitted");
    }
}
