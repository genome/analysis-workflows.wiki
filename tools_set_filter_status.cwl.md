
Documentation for set_filter_status.cwl
=======================================


**This page is auto-generated. Do not edit.**
# Overview


create filtered VCF
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File|['.tbi']|
|filtered_vcf|||File|['.tbi']|
|reference|||['string', 'File']|['.fai', '^.dict']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|merged_vcf|||File||
