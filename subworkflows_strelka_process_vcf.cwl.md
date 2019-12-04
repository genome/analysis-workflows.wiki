
Documentation for strelka_process_vcf.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


process VCF workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|processed_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|add_gt|[tools/add_strelka_gt.cwl](https://github.com/genome/analysis-workflows/wiki/tools_add_strelka_gt.cwl)|
|bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
