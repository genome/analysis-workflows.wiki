
Documentation for docm_germline.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Detect DoCM variants
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['^.bai']|
|docm_vcf|||File|['.tbi']|
|interval_list|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unfiltered_vcf|||File||
|filtered_vcf|||File|['.tbi']|
