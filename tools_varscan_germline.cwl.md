
Documentation for varscan_germline.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


varscan v2.4.2 germline
# Docker Requirement


mgibio/varscan_helper-cwl:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|strand_filter|||int?||
|min_coverage|||int?||
|min_var_freq|||float?||
|min_reads|||int?||
|p_value|||float?||
|sample_name|||string||
|roi_bed|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|variants|||File||
