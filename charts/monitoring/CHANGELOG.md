# Changelog

## [0.1.2](https://github.com/7K-Hiroba/monitoring/compare/chart-monitoring-v0.1.1...chart-monitoring-v0.1.2) (2026-12-07)


### Features

* add full Mimir observability stack ([d3d2161](https://github.com/7K-Hiroba/monitoring/commit/d3d2161d473b0b7db24e53775a236af6005efd9e))
* add KRO full observability stack ([4288947](https://github.com/7K-Hiroba/monitoring/commit/4288947437efc386ffa5c3c3da7c3a849033fcca))


### Bug Fixes

* align hosted chart and integration tests ([8edd7cc](https://github.com/7K-Hiroba/monitoring/commit/8edd7ccf77ac29e10fec31c8b8bf72e76845b13f))
* bind Loki telemetry to organization ([259cc0d](https://github.com/7K-Hiroba/monitoring/commit/259cc0d25177fadb29980f799a98fc68d0477a1e))
* complete external storage and CI rule selection ([74419a2](https://github.com/7K-Hiroba/monitoring/commit/74419a2833d78205faa6c51accb47e69ae71cf65))
* correct classic ingestion and KRO values ([4f1c933](https://github.com/7K-Hiroba/monitoring/commit/4f1c93306f14c4c592f88671a976020c7027fc3f))
* fit client collectors in disposable kind cluster ([c08e54b](https://github.com/7K-Hiroba/monitoring/commit/c08e54b610c102dab56aa56b1fbd4d3ef2b01b4d))
* make full stack runnable in clean CI ([08173b8](https://github.com/7K-Hiroba/monitoring/commit/08173b86a769b1e7b765a63efb0ab56d6f1114dc))
* prepare signed monitoring release ([a4dc9f9](https://github.com/7K-Hiroba/monitoring/commit/a4dc9f9399412bb0b60a03ac91c54169c2f2220e))
* prepare signed monitoring release ([a088681](https://github.com/7K-Hiroba/monitoring/commit/a088681e4455399862f2eb076b30f3b7043a6e58))
* route Grafana queries to Mimir API ([7947538](https://github.com/7K-Hiroba/monitoring/commit/7947538db495649ecb98ba8cfbe92318a43eeb23))
* serialize full monitoring stack convergence in kind ([7a1d47e](https://github.com/7K-Hiroba/monitoring/commit/7a1d47e6bf61558f0806e4a7d1c8925d09befe0f))
* stabilize hosted monitoring CI ([bf52fac](https://github.com/7K-Hiroba/monitoring/commit/bf52fac546eba9b085ab39ca98ed044872ea4679))
* stabilize single-replica Loki and kind images ([36f9a2b](https://github.com/7K-Hiroba/monitoring/commit/36f9a2bb27a2a1d4af7b08511d921a260e011056))
* use OCI for remaining chart dependencies ([ac5d004](https://github.com/7K-Hiroba/monitoring/commit/ac5d00434e04969b9111b01b7c40cb8f645aa28f))
* use official OCI for Mimir and Grafana ([ae3ef06](https://github.com/7K-Hiroba/monitoring/commit/ae3ef063247d733f30ebd1a0c6f6135f193396d4))
* validate real Alloy inputs end to end ([cd63f0e](https://github.com/7K-Hiroba/monitoring/commit/cd63f0e2a8285b51ad07a505ae2363395da482a8))
* validate single-ingester runtime smoke ([2f519c9](https://github.com/7K-Hiroba/monitoring/commit/2f519c96e5087b3f2eaf9d6c5f77664f653ef7c7))

## [0.1.1](https://github.com/7K-Hiroba/monitoring/compare/chart-monitoring-v0.1.0...chart-monitoring-v0.1.1) (2026-12-02)


### Features

* add full Mimir observability stack ([d3d2161](https://github.com/7K-Hiroba/monitoring/commit/d3d2161d473b0b7db24e53775a236af6005efd9e))
* add KRO full observability stack ([4288947](https://github.com/7K-Hiroba/monitoring/commit/4288947437efc386ffa5c3c3da7c3a849033fcca))
* support filtered monitoring release selection ([cfd8c55](https://github.com/7K-Hiroba/monitoring/commit/cfd8c5543427094af89640e3818391efadebec4f))


### Bug Fixes

* align hosted chart and integration tests ([8edd7cc](https://github.com/7K-Hiroba/monitoring/commit/8edd7ccf77ac29e10fec31c8b8bf72e76845b13f))
* bind Loki telemetry to organization ([259cc0d](https://github.com/7K-Hiroba/monitoring/commit/259cc0d25177fadb29980f799a98fc68d0477a1e))
* complete external storage and CI rule selection ([74419a2](https://github.com/7K-Hiroba/monitoring/commit/74419a2833d78205faa6c51accb47e69ae71cf65))
* correct classic ingestion and KRO values ([4f1c933](https://github.com/7K-Hiroba/monitoring/commit/4f1c93306f14c4c592f88671a976020c7027fc3f))
* fail closed on non-producer releases ([172f861](https://github.com/7K-Hiroba/monitoring/commit/172f861ad9d7dae199601dd929befe09479876ea))
* fit client collectors in disposable kind cluster ([c08e54b](https://github.com/7K-Hiroba/monitoring/commit/c08e54b610c102dab56aa56b1fbd4d3ef2b01b4d))
* make full stack runnable in clean CI ([08173b8](https://github.com/7K-Hiroba/monitoring/commit/08173b86a769b1e7b765a63efb0ab56d6f1114dc))
* prepare signed monitoring release ([a4dc9f9](https://github.com/7K-Hiroba/monitoring/commit/a4dc9f9399412bb0b60a03ac91c54169c2f2220e))
* prepare signed monitoring release ([a088681](https://github.com/7K-Hiroba/monitoring/commit/a088681e4455399862f2eb076b30f3b7043a6e58))
* route Grafana queries to Mimir API ([7947538](https://github.com/7K-Hiroba/monitoring/commit/7947538db495649ecb98ba8cfbe92318a43eeb23))
* serialize full monitoring stack convergence in kind ([7a1d47e](https://github.com/7K-Hiroba/monitoring/commit/7a1d47e6bf61558f0806e4a7d1c8925d09befe0f))
* stabilize hosted monitoring CI ([bf52fac](https://github.com/7K-Hiroba/monitoring/commit/bf52fac546eba9b085ab39ca98ed044872ea4679))
* stabilize single-replica Loki and kind images ([36f9a2b](https://github.com/7K-Hiroba/monitoring/commit/36f9a2bb27a2a1d4af7b08511d921a260e011056))
* use OCI for remaining chart dependencies ([ac5d004](https://github.com/7K-Hiroba/monitoring/commit/ac5d00434e04969b9111b01b7c40cb8f645aa28f))
* use official OCI for Mimir and Grafana ([ae3ef06](https://github.com/7K-Hiroba/monitoring/commit/ae3ef063247d733f30ebd1a0c6f6135f193396d4))
* validate component release metadata ([a96ce64](https://github.com/7K-Hiroba/monitoring/commit/a96ce644118730728a12c29b65824b4cd8f57cd2))
* validate real Alloy inputs end to end ([cd63f0e](https://github.com/7K-Hiroba/monitoring/commit/cd63f0e2a8285b51ad07a505ae2363395da482a8))
* validate single-ingester runtime smoke ([2f519c9](https://github.com/7K-Hiroba/monitoring/commit/2f519c96e5087b3f2eaf9d6c5f77664f653ef7c7))
