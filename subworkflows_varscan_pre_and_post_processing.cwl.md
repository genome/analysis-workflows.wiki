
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

# Steps

|Name|CWL Run|
| :--- | :--- |
|intervals_to_bed|[tools/intervals_to_bed.cwl](https://github.com/genome/analysis-workflows/wiki/tools_intervals_to_bed.cwl)|
|varscan|[subworkflows/varscan.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_varscan.cwl)|
|bgzip_and_index_snvs|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|bgzip_and_index_hc_snvs|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|bgzip_and_index_indels|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|bgzip_and_index_hc_indels|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|merge_snvs|[tools/set_filter_status.cwl](https://github.com/genome/analysis-workflows/wiki/tools_set_filter_status.cwl)|
|index_snvs|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|merge_indels|[tools/set_filter_status.cwl](https://github.com/genome/analysis-workflows/wiki/tools_set_filter_status.cwl)|
|index_indels|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|merge|[tools/merge_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_vcf.cwl)|
|rename_tumor_sample|[tools/replace_vcf_sample_name.cwl](https://github.com/genome/analysis-workflows/wiki/tools_replace_vcf_sample_name.cwl)|
|rename_normal_sample|[tools/replace_vcf_sample_name.cwl](https://github.com/genome/analysis-workflows/wiki/tools_replace_vcf_sample_name.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|filter|[subworkflows/fp_filter.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_fp_filter.cwl)|
