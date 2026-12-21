# database-fixture-generator

Generate deterministic linked teams and tasks for SQLite tests.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Enable foreign keys on an empty test connection, run `migrate(db)` then `seed(db, 3, 2)`. Expect three teams and six tasks, with stable composite keys on rerun.

## Limitations

Use an isolated fixture database. Seeding appends missing records and never clears unrelated rows. Smaller reruns leave existing data in place.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
