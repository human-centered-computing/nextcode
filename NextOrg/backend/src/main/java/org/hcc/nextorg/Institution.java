package org.hcc.nextorg;
import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;
@Entity @Table(name="institutions")
class Institution {
    @Id UUID id;
    @Column(name="institution_key",nullable=false,length=100) String key;
    @Column(nullable=false,length=200) String name;
    @Column(nullable=false,length=253) String domain;
    @Column(length=1000) String website;
    @Column(nullable=false) boolean active;
    @Version long version;
    @Column(name="manual_override",nullable=false) boolean manualOverride;
    @Column(name="created_at",nullable=false) Instant createdAt;
    @Column(name="updated_at",nullable=false) Instant updatedAt;
    protected Institution() { }
}
