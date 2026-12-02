package org.hcc.nextorg;
import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;
@Entity @Table(name="organization_units")
class OrgUnit {
    @Id @Column(length=100) String id;
    @Column(name="institution_id",nullable=false) UUID institutionId;
    @Column(name="parent_id",length=100) String parentId;
    @Column(nullable=false,length=200) String name;
    @Column(nullable=false,length=24) String category;
    @Column(nullable=false,length=24) String kind;
    @Column(name="source_url",length=1000) String sourceUrl;
    @Column(nullable=false) boolean active;
    @Column(nullable=false) boolean selectable;
    @Column(name="sort_order",nullable=false) int sortOrder;
    @Version long version;
    @Column(name="manual_override",nullable=false) boolean manualOverride;
    @Column(name="created_at",nullable=false) Instant createdAt;
    @Column(name="updated_at",nullable=false) Instant updatedAt;
    protected OrgUnit() { }
}
