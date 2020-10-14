
Documentation for collect_gc_bias_metrics.cwl
=============================================


**This page is auto-generated. Do not edit.**
# Overview


collect gc bias metrics
# Docker Requirement


broadinstitute/picard:2.23.6
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sample_name|||string?||
|bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|metric_accumulation_level|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|gc_bias_metrics|||File||
|gc_bias_metrics_chart|||File||
|gc_bias_metrics_summary|||File||
