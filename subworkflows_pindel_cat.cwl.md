
Documentation for pindel_cat.cwl
================================


**This page is auto-generated. Do not edit.**
# Overview


Per-region pindel
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|region_file|||File||
|insert_size|||int||
|tumor_sample_name|||string||
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|per_region_pindel_out|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|pindel|[tools/pindel.cwl](https://github.com/genome/analysis-workflows/wiki/tools_pindel.cwl)|
|cat|[tools/cat_out.cwl](https://github.com/genome/analysis-workflows/wiki/tools_cat_out.cwl)|
