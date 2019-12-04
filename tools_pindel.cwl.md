
Documentation for pindel.cwl
============================


**This page is auto-generated. Do not edit.**
# Overview


pindel v0.2.5b8
# Docker Requirement


mgibio/cle:v1.4.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|insert_size|||int||
|tumor_sample_name|||string||
|normal_sample_name|||string||
|reference|||['string', 'File']|['.fai', '^.dict']|
|chromosome|||string?||
|region_file|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|deletions|||File||
|insertions|||File||
|tandems|||File||
|long_insertions|||File||
|inversions|||File||
