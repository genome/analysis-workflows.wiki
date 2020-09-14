
Documentation for normalize_variants.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


Normalize variants
# Docker Requirement


broadinstitute/gatk:4.1.8.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|vcf|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|normalized_vcf|||File|['.tbi']|
