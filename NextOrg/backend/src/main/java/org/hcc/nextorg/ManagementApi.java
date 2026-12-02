package org.hcc.nextorg;

import jakarta.validation.Valid;
import jakarta.validation.constraints.Min;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/nextorg/institutions")
class ManagementApi {
    record Revision(@Min(0) long version) { }
    private final OrganizationManagement service;
    ManagementApi(OrganizationManagement service) {this.service=service;}
    @GetMapping Object institutions(@AuthenticationPrincipal Jwt jwt) {return service.institutions(jwt);}
    @GetMapping("/{institution}") Object institution(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution) {return service.institution(jwt,institution);}
    @PostMapping("/{institution}") @ResponseStatus(HttpStatus.CREATED)
    Object create(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@Valid @RequestBody OrganizationManagement.InstitutionInput input) {return service.createInstitution(jwt,institution,input);}
    @PutMapping("/{institution}") Object update(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@RequestParam long version,@Valid @RequestBody OrganizationManagement.InstitutionInput input) {return service.updateInstitution(jwt,institution,version,input);}
    @PostMapping("/{institution}/deactivate") Object deactivate(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@Valid @RequestBody Revision revision) {return service.institutionState(jwt,institution,revision.version(),false);}
    @PostMapping("/{institution}/activate") Object activate(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@Valid @RequestBody Revision revision) {return service.institutionState(jwt,institution,revision.version(),true);}
    @DeleteMapping("/{institution}") @ResponseStatus(HttpStatus.NO_CONTENT)
    void delete(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@RequestParam long version) {service.deleteInstitution(jwt,institution,version);}
    @GetMapping("/{institution}/units") Object units(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution) {return service.units(jwt,institution);}
    @PostMapping("/{institution}/units") @ResponseStatus(HttpStatus.CREATED)
    Object createUnit(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@Valid @RequestBody OrganizationManagement.UnitInput input) {return service.createUnit(jwt,institution,input);}
    @PutMapping("/{institution}/units/{id}") Object updateUnit(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@PathVariable String id,@RequestParam long version,@Valid @RequestBody OrganizationManagement.UnitInput input) {return service.updateUnit(jwt,institution,id,version,input);}
    @PostMapping("/{institution}/units/{id}/deactivate") Object deactivateUnit(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@PathVariable String id,@Valid @RequestBody Revision revision) {return service.unitState(jwt,institution,id,revision.version(),false);}
    @PostMapping("/{institution}/units/{id}/activate") Object activateUnit(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@PathVariable String id,@Valid @RequestBody Revision revision) {return service.unitState(jwt,institution,id,revision.version(),true);}
    @DeleteMapping("/{institution}/units/{id}") @ResponseStatus(HttpStatus.NO_CONTENT)
    void deleteUnit(@AuthenticationPrincipal Jwt jwt,@PathVariable UUID institution,@PathVariable String id,@RequestParam long version) {service.deleteUnit(jwt,institution,id,version);}
}
