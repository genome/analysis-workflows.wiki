
Documentation for filter_vcf_mapq0.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


filter vcf for variants with high percentage of mapq0 reads
# Docker Requirement


mgibio/mapq0-filter:v0.3.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|tumor_bam|||File|['.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|threshold|||float||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|mapq0_filtered_vcf|||File||
