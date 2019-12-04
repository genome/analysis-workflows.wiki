
Documentation for collect_wgs_metrics.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


collect WGS metrics
# Docker Requirement


mgibio/picard-cwl:2.18.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sample_name|||string?||
|bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|intervals|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|wgs_metrics|||File||
