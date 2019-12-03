
Documentation for docm_cle.cwl
==============================


**This page is auto-generated. Do not edit.**
# Overview


Detect Docm variants
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|docm_vcf|||File|['.tbi']|
|interval_list|||File||
|filter_docm_variants|||boolean||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|docm_variants_vcf|||File|['.tbi']|
