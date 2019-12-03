
Documentation for pindel_region.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Run pindel on provided region
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||string||
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|region_file|||File||
|insert_size|||int||
|ref_name|||string?||
|output_name|||string?||
|tumor_sample_name|||string||
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|pindel_region_vcf|||File|['.tbi']|
