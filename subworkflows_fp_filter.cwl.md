
Documentation for fp_filter.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


fp_filter workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['.bai', '^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|vcf|||File|['.tbi']|
|variant_caller|||string||
|sample_name|||string?||
|min_var_freq|||float?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unfiltered_vcf|||File|['.tbi']|
|filtered_vcf|||File|['.tbi']|
