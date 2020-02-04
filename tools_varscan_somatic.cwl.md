
Documentation for varscan_somatic.cwl
=====================================


**This page is auto-generated. Do not edit.**
# Overview


varscan v2.4.2 somatic
# Docker Requirement


mgibio/cle:v1.3.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|strand_filter|||int?||
|min_coverage|||int?||
|min_var_freq|||float?||
|p_value|||float?||
|roi_bed|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|snvs|||File||
|indels|||File||
