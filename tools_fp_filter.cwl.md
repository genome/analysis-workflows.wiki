
Documentation for fp_filter.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


False Positive filter
# Docker Requirement


mgibio/fp_filter-cwl:1.0.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File||
|vcf|||File||
|output_vcf_basename|||string?||
|sample_name|||string?||
|min_var_freq|||float?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||
