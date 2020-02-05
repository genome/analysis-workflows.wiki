
Documentation for pon_combine_variants.cwl
==========================================


**This page is auto-generated. Do not edit.**
# Overview


CombineVariants for Panel of Normals
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||string||
|interval_list|||File?||
|normal_vcfs|||{'type': 'array', 'items': 'File', 'inputBinding': {'prefix': '-V'}}|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|combined_vcf|||File||
