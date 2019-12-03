
Documentation for qc_wgs_mouse.cwl
==================================


**This page is auto-generated. Do not edit.**
# Overview


WGS QC workflow mouse
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|picard_metric_accumulation_level|||string||
|minimum_mapping_quality|||int?||
|minimum_base_quality|||int?||
|per_base_intervals|||../types/labelled_file.yml#labelled_file[]||
|per_target_intervals|||../types/labelled_file.yml#labelled_file[]||
|summary_intervals|||../types/labelled_file.yml#labelled_file[]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|insert_size_metrics|||File||
|insert_size_histogram|||File||
|alignment_summary_metrics|||File||
|gc_bias_metrics|||File||
|wgs_metrics|||File||
|gc_bias_metrics_chart|||File||
|gc_bias_metrics_summary|||File||
|flagstats|||File||
|per_base_coverage_metrics|||File[]||
|per_base_hs_metrics|||File[]||
|per_target_coverage_metrics|||File[]||
|per_target_hs_metrics|||File[]||
|summary_hs_metrics|||File[]||
|bamcoverage_bigwig|||File||
