package org.hcc.nextorg;
import org.springframework.http.*;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;
@RestController
@RequestMapping("/api/nextorg/units")
class DirectoryApi {
    private final UnitCatalog catalog;
    private final OrgAuthorization authorization;
    DirectoryApi(UnitCatalog catalog,OrgAuthorization authorization) {this.catalog=catalog;this.authorization=authorization;}
    @GetMapping ResponseEntity<UnitCatalog.Directory> directory(@AuthenticationPrincipal Jwt jwt) {authorization.require(jwt,"view",catalog.directory().institutionId());return ResponseEntity.ok().cacheControl(CacheControl.noStore()).body(catalog.directory());}
    @GetMapping("/{id}") ResponseEntity<UnitCatalog.Unit> unit(@AuthenticationPrincipal Jwt jwt,@PathVariable String id) {
        authorization.require(jwt,"view",catalog.directory().institutionId());
        return ResponseEntity.ok().cacheControl(CacheControl.noStore()).body(catalog.unit(id).orElseThrow(()->new ResponseStatusException(HttpStatus.NOT_FOUND)));
    }
}
