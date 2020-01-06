
Documentation for combine_variants_concordance.cwl
==================================================


**This page is auto-generated. Do not edit.**
# Overview


CombineVariants (GATK 3.6)
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|base_vcf|||File|['.tbi']|
|query_vcf|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|combined_vcf|||File||
