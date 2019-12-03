
Documentation for filter_vcf_mouse.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


Apply filters to VCF file
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|filter_mapq0_threshold|||float||
|tumor_bam|||File|['.bai']|
|do_cle_vcf_filter|||boolean||
|filter_somatic_llr_threshold|||float||
|reference|||['string', 'File']|['.fai', '^.dict']|
|filter_minimum_depth|||int||
|tumor_sample_name|||string||
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||
