> Spec › [07 — Data Model](../07-data-model.md) › §1

## 1. Enums

```sql
create type user_role      as enum ('undergrad','grad','faculty','staff','other');
create type gender         as enum ('woman','man','nonbinary','undisclosed');
create type verification   as enum ('email','document','cas_siga','cafe');   -- highest achieved
create type driver_status  as enum ('none','pending','verified','rejected','suspended');
create type direction      as enum ('to_campus','from_campus');
create type ride_status    as enum ('open','full','in_progress','completed','cancelled');
create type request_status as enum ('pending','accepted','declined','cancelled','released','no_show','waitlisted');
                           -- 'waitlisted' added 2026-12-02: waiting list on a full ride (13 §6.6)
create type report_status  as enum ('open','in_review','resolved','dismissed');
create type report_category as enum ('harassment','dangerous_driving','no_show','overcharge','fraud','other');
create type fee_status      as enum ('pending','paid','expired','waived','refunded');
```
