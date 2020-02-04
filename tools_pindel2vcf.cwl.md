
Documentation for pindel2vcf.cwl
================================


**This page is auto-generated. Do not edit.**
# Overview


pindel v0.2.5b8
# Docker Requirement


mgibio/cle:v1.3.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|pindel_out|||File||
|reference|||['string', 'File']|['.fai', '^.dict']|
|ref_name|||string?||
|min_supporting_reads|||int?||
|output_name|||string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|pindel_vcf|||File||
