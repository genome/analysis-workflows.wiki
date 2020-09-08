
Documentation for filter_vcf_somatic_llr.cwl
============================================


**This page is auto-generated. Do not edit.**
# Overview


use the binomial/llr somatic filter to weed out low confidence variants
# Docker Requirement


mgibio/somatic-llr-filter:v0.4.3
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|threshold|||float||
|tumor_sample_name|||string||
|normal_sample_name|||string||
|tumor_purity||tumor cellularity fraction (range 0 to 1) - default 1|float?||
|normal_contamination_rate||fraction of tumor present in the normal sample (range 0 to 1) - default 0|float?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|somatic_llr_filtered_vcf|||File||
