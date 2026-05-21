output "service_account_id" {
  value = yandex_iam_service_account.book_api_sa.id
}

output "container_registry_id" {
  value = yandex_container_registry.book_api_registry.id
}

output "database_host" {
  value     = yandex_mdb_postgresql_cluster.book_db.host[0].fqdn
  sensitive = true
}

output "container_id" {
  value = yandex_serverless_container.book_api.id
}

