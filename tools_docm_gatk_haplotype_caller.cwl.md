
Documentation for docm_gatk_haplotype_caller.cwl
================================================


**This page is auto-generated. Do not edit.**
# Overview


HaplotypeCaller (GATK4)
# Docker Requirement


broadinstitute/gatk:4.1.2.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|normal_bam|||File?|['^.bai']|
|bam|||File|['^.bai']|
|docm_vcf|||File|['.tbi']|
|interval_list|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|docm_raw_variants|||File||
