package org.hcc.nextorg;
import com.nimbusds.jose.jwk.*;
import com.nimbusds.jose.jwk.source.ImmutableJWKSet;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.*;
import org.springframework.context.annotation.*;
import org.springframework.security.oauth2.jose.jws.SignatureAlgorithm;
import org.springframework.security.oauth2.jwt.*;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import java.security.*;
import java.security.interfaces.RSAPublicKey;
import java.security.interfaces.RSAPrivateKey;
import java.time.Instant;
import java.util.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
@SpringBootTest @AutoConfigureMockMvc @ActiveProfiles("test") @Import(DirectoryApiTests.Tokens.class)
class DirectoryApiTests {
    static final String ISSUER="https://identity.example.invalid/realms/test";
    static final RSAKey KEY=key();
    static RSAKey key() {
        try {var generator=KeyPairGenerator.getInstance("RSA");generator.initialize(2048);var pair=generator.generateKeyPair();
            return new RSAKey.Builder((RSAPublicKey)pair.getPublic()).privateKey((RSAPrivateKey)pair.getPrivate()).keyID("synthetic-test-key").build();}
        catch(GeneralSecurityException e) {throw new IllegalStateException(e);}
    }
    @TestConfiguration static class Tokens {
        @Bean JwtDecoder jwtDecoder() throws Exception {
            var decoder=NimbusJwtDecoder.withPublicKey(KEY.toRSAPublicKey()).build();
            decoder.setJwtValidator(SecurityConfiguration.validators(ISSUER,"nextorg-api"));return decoder;
        }
    }
    @Autowired MockMvc mvc;
    String token(String owner) {return token(owner,ISSUER,"nextorg-api",Instant.now().plusSeconds(600));}
    String token(String owner,String issuer,String audience,Instant expires) {
        return token(owner,issuer,audience,expires,List.of("nextorg.view"),"bffb3544-1500-49ab-9e11-c3b4c5271736");
    }
    String token(String owner,String issuer,String audience,Instant expires,List<String> roles,String institution) {
        var encoder=new NimbusJwtEncoder(new ImmutableJWKSet<>(new JWKSet(KEY)));
        var claims=JwtClaimsSet.builder().issuer(issuer).subject(owner).audience(List.of(audience)).issuedAt(expires.minusSeconds(600)).expiresAt(expires).claim("realm_access",Map.of("roles",roles)).claim("institution_id",institution).build();
        return encoder.encode(JwtEncoderParameters.from(JwsHeader.with(SignatureAlgorithm.RS256).build(),claims)).getTokenValue();
    }
    @Test void deniesAnonymousAndUnrelatedAudience() throws Exception {
        mvc.perform(get("/api/nextorg/units")).andExpect(status().isUnauthorized());
        mvc.perform(get("/api/nextorg/units").header("Authorization","Bearer "+token("reader",ISSUER,"unrelated",Instant.now().plusSeconds(600)))).andExpect(status().isUnauthorized());
    }
    @Test void returnsOnlyConfiguredInstitutionAndSafeMetadata() throws Exception {
        mvc.perform(get("/api/nextorg/units").header("Authorization","Bearer "+token("reader"))).andExpect(status().isOk())
            .andExpect(header().string("Cache-Control","no-store")).andExpect(jsonPath("$.institutionId").value("bffb3544-1500-49ab-9e11-c3b4c5271736"))
            .andExpect(jsonPath("$.units[1].id").value("synthetic-unit")).andExpect(jsonPath("$.units[1].selectable").value(true));
    }
    @Test void unknownEntryDoesNotExistAndCatalogHasNoWriteEndpoint() throws Exception {
        mvc.perform(get("/api/nextorg/units/missing").header("Authorization","Bearer "+token("reader"))).andExpect(status().isNotFound());
        mvc.perform(post("/api/nextorg/units").header("Authorization","Bearer "+token("reader"))).andExpect(status().isMethodNotAllowed());
    }
    @Test void signedTokenWithoutPermissionOrWithWrongInstitutionIsForbidden() throws Exception {
        for(var roles:List.of(List.<String>of(),List.of("nextlife.admin"),List.of("nextorg.delete"))) {
            mvc.perform(get("/api/nextorg/units").header("Authorization","Bearer "+token("reader",ISSUER,"nextorg-api",Instant.now().plusSeconds(600),roles,"bffb3544-1500-49ab-9e11-c3b4c5271736"))).andExpect(status().isForbidden());
        }
        mvc.perform(get("/api/nextorg/units").header("Authorization","Bearer "+token("reader",ISSUER,"nextorg-api",Instant.now().plusSeconds(600),List.of("nextorg.view"),UUID.randomUUID().toString()))).andExpect(status().isForbidden());
    }
    @Test void readerCannotCreateUnitsThroughManagementApi() throws Exception {
        mvc.perform(post("/api/nextorg/institutions/bffb3544-1500-49ab-9e11-c3b4c5271736/units")
            .header("Authorization","Bearer "+token("reader")).contentType("application/json")
            .content("{\"name\":\"Unauthorized\",\"category\":\"ACADEMIC\",\"kind\":\"UNIT\",\"selectable\":true}"))
            .andExpect(status().isForbidden());
    }
    @Test void workloadTargetsRequireDedicatedPermissionAndMatchingInstitution() throws Exception {
        String institution="bffb3544-1500-49ab-9e11-c3b4c5271736";
        String reader=token("workload",ISSUER,"nextorg-api",Instant.now().plusSeconds(600),List.of("nextorg.routing.read"),institution);
        mvc.perform(get("/api/nextorg/routing-targets?institutionId="+institution).header("Authorization","Bearer "+reader))
            .andExpect(status().isOk()).andExpect(jsonPath("$.institutionId").value(institution)).andExpect(header().string("Cache-Control","no-store"));
        mvc.perform(get("/api/nextorg/routing-targets?institutionId="+UUID.randomUUID()).header("Authorization","Bearer "+reader)).andExpect(status().isForbidden());
        mvc.perform(get("/api/nextorg/routing-targets?institutionId="+institution).header("Authorization","Bearer "+token("ordinary-viewer"))).andExpect(status().isForbidden());
        mvc.perform(get("/api/nextorg/institutions/"+institution+"/units").header("Authorization","Bearer "+reader)).andExpect(status().isForbidden());
    }
}
