
Documentation for pvacseq_combine_variants.cwl
==============================================


**This page is auto-generated. Do not edit.**
# Overview


Combine germline and somatic vcf for pVACseq phasing
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|germline_vcf|||File|['.tbi']|
|somatic_vcf|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|combined_vcf|||File||
