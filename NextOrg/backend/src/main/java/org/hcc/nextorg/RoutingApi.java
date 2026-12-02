package org.hcc.nextorg;

import java.util.UUID;
import org.springframework.http.*;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

@RestController
class RoutingApi {
    private final UnitCatalog catalog;
    private final OrgAuthorization authorization;
    RoutingApi(UnitCatalog catalog,OrgAuthorization authorization){this.catalog=catalog;this.authorization=authorization;}
    @GetMapping("/api/nextorg/routing-targets")
    ResponseEntity<UnitCatalog.Directory> targets(@AuthenticationPrincipal Jwt identity,@RequestParam UUID institutionId){
        authorization.require(identity,"routing.read",institutionId);
        return ResponseEntity.ok().cacheControl(CacheControl.noStore()).body(catalog.directory(institutionId));
    }
}
