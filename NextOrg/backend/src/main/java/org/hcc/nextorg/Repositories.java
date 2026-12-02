package org.hcc.nextorg;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.*;
interface InstitutionRepository extends JpaRepository<Institution,UUID> { }
interface UnitRepository extends JpaRepository<OrgUnit,String> {
    List<OrgUnit> findByInstitutionIdOrderBySortOrderAscIdAsc(UUID institutionId);
    boolean existsByInstitutionId(UUID institutionId);
    boolean existsByInstitutionIdAndParentId(UUID institutionId,String parentId);
}
interface ChangeRepository extends JpaRepository<OrgChange,UUID> {
 boolean existsByEntityIdAndEntityTypeAndOperation(String entityId,String entityType,String operation);
}
