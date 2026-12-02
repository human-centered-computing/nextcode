package org.hcc.nextorg;
import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;
@Entity @Table(name="organization_changes")
class OrgChange {
    @Id UUID id;
    @Column(name="institution_id",nullable=false) UUID institutionId;
    @Column(name="entity_id",nullable=false,length=100) String entityId;
    @Column(name="entity_type",nullable=false,length=24) String entityType;
    @Column(nullable=false,length=24) String operation;
    @Column(name="actor_subject",nullable=false,length=200) String actor;
    @Column(nullable=false) long version;
    @Column(name="occurred_at",nullable=false) Instant occurredAt;
    protected OrgChange() { }
}
