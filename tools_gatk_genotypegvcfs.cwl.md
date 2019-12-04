
Documentation for gatk_genotypegvcfs.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


GATK HaplotypeCaller
# Docker Requirement


mgibio/gatk-cwl:3.5.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|gvcfs|||{'type': 'array', 'items': 'File', 'inputBinding': {'prefix': '--variant'}}||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|genotype_vcf|||File|['.tbi']|
