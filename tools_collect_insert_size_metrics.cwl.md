
Documentation for collect_insert_size_metrics.cwl
=================================================


**This page is auto-generated. Do not edit.**
# Overview


collect insert size metrics
# Docker Requirement


broadinstitute/picard:2.23.6
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|metric_accumulation_level|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|insert_size_metrics|||File||
|insert_size_histogram|||File||
