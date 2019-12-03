
Documentation for mutect.cwl
============================


**This page is auto-generated. Do not edit.**
# Overview


mutect parallel workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|tumor_bam|||File|['^.bai', '.bai']|
|normal_bam|||File?|['^.bai']|
|interval_list|||File||
|scatter_count|||int||
|tumor_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unfiltered_vcf|||File|['.tbi']|
|filtered_vcf|||File|['.tbi']|
