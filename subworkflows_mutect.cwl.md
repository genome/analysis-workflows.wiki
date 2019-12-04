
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

# Steps

|Name|CWL Run|
| :--- | :--- |
|split_interval_list|[tools/split_interval_list.cwl](https://github.com/genome/analysis-workflows/wiki/tools_split_interval_list.cwl)|
|mutect|[tools/mutect.cwl](https://github.com/genome/analysis-workflows/wiki/tools_mutect.cwl)|
|merge|[tools/merge_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_vcf.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|filter|[subworkflows/fp_filter.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_fp_filter.cwl)|
