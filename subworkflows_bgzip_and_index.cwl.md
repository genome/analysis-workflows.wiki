
Documentation for bgzip_and_index.cwl
=====================================


**This page is auto-generated. Do not edit.**
# Overview


bgzip and index VCF
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|indexed_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
