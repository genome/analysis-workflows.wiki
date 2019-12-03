
Documentation for varscan_pre_and_post_processing.cwl
=====================================================


**This page is auto-generated. Do not edit.**
# Overview


Varscan Workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|tumor_bam|||File|['^.bai', '.bai']|
|normal_bam|||File|['^.bai']|
|interval_list|||File||
|strand_filter|||int?||
|min_coverage|||int?||
|min_var_freq|||float?||
|p_value|||float?||
|max_normal_freq|||float?||
|normal_sample_name|||string||
|tumor_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unfiltered_vcf|||File|['.tbi']|
|filtered_vcf|||File|['.tbi']|
