
Documentation for panel_of_normals.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


mutect panel-of-normals workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||string||
|normal_bams|||File[]|['^.bai']|
|interval_list|||File||
|scatter_count|||int||
|dbsnp_vcf|||File?|['.tbi']|
|cosmic_vcf|||File?|['.tbi']|
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|pon_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|mutect|[subworkflows/mutect.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_mutect.cwl)|
|combine|[tools/pon_combine_variants.cwl](https://github.com/genome/analysis-workflows/wiki/tools_pon_combine_variants.cwl)|
