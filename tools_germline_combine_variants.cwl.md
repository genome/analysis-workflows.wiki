
Documentation for germline_combine_variants.cwl
===============================================


**This page is auto-generated. Do not edit.**
# Overview


CombineVariants (GATK 3.6)
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|varscan_vcf|||File|['.tbi']|
|docm_vcf|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|combined_vcf|||File||
