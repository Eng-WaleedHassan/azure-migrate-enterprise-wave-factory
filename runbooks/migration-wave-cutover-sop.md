# Enterprise Migration Wave Cutover SOP

- **T-72h**: Reduce internal DNS TTL for migrating FQDNs to `300` seconds; verify Azure Migrate replication RPO < 5 minutes.
- **T-24h**: Execute isolated **Test Migration** in `vnet-migration-test` and sign off application smoke tests.
- **T-0 (Cutover)**: Stop source application services cleanly, trigger final delta sync + Migrate with shutdown, update DNS A records, run `Invoke-PostMigrationValidation.ps1`, and bind Azure Backup policy immediately.
