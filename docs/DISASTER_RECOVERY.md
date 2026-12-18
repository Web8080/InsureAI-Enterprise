# Disaster recovery

## Proposed objectives

These are **proposed targets** for the insurer to ratify against its risk
appetite and regulatory obligations. They are not measured recovery
performance, and no restore has been timed against production data,
because there is no production deployment yet.

| Objective | Proposed target |
|---|---|
| RPO, operational database | 1 hour or better with RDS automated backups and transaction logs; 24 hours worst case from daily snapshots |
| RPO, documents | Near zero for versioned S3 objects; delete protection through versioning |
| RTO, platform restore in region | 4 hours |
| RTO, full region loss | 24 hours, manual rebuild from terraform in a second region |

## What is backed up

- RDS PostgreSQL: automated backups, 7-day retention in terraform,
  point-in-time restore within the retention window. Extend retention and
  copy snapshots cross-region for prod.
- S3 documents and data-lake buckets: versioning enabled, encryption,
  public access blocked. Enable MFA delete and cross-region replication
  for prod documents.
- Secrets: Secrets Manager with recovery window; terraform can regenerate
  application secrets, after which sessions invalidate and tasks restart.
- Infrastructure: terraform state in a versioned, encrypted remote backend
  (see `terraform/providers.tf`), so the platform rebuilds from code.
- Warehouse: Snowflake Time Travel and fail-safe in a real account; the
  local warehouse rebuilds from source exports by rerunning the pipeline.
- Code and configuration: git history plus CI-built images in the registry.

## Restore procedures

Database point-in-time restore:

1. Identify the target time before the incident. Stop writes if the
   incident is ongoing corruption.
2. Restore RDS to a new instance at that time. Never restore over the
   live instance in place.
3. Validate: row counts on customers, policies, claims; latest audit
   event; a known claim read through the API against a staging task.
4. Point `DATABASE_URL` in Secrets Manager at the restored instance,
   restart backend tasks, watch `/health` and error rates.
5. Reconcile work created after the restore point from audit events and
   communications records with operations staff.

Documents: restore prior object versions from S3 versioning; a bulk
restore uses S3 Batch Operations. Verify SHA-256 metadata against the
database for sampled documents before reopening downloads.

Full rebuild: `terraform apply` in the target region with prod variables,
restore the database snapshot, replicate or restore buckets, rebuild
frontend image with the new public origin, update DNS. Warehouse layers
rebuild by rerunning loads from the data lake.

## Testing recovery

A backup that has never been restored is a hope, not a control. Proposed
cadence: quarterly restore drill into an isolated environment with timed
RTO measurement, annual region-loss game day, and a restore check after
any change to backup configuration. Record drill results with dates and
actual timings; replace the proposed targets above with measured figures
only after drills produce them.

## Incident order of operations

Protect people and data first (pause agents, revoke compromised
credentials, stop writes if corruption is spreading), then restore
service, then reconcile records, then write the incident review with
timeline, impact and follow-ups. Regulatory notification duties belong to
the insurer's compliance function and run in parallel, not after.
