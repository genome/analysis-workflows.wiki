
Documentation for sv_depth_caller_filter.cwl
============================================


**This page is auto-generated. Do not edit.**
# Overview


Filter single sample sv vcf from depth callers(cnvkit/cnvnator)
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|deletion_depth|||double?||
|duplication_depth|||double?||
|reference|||string||
|min_sv_size|||int?||
|output_vcf_name|||string?||
|sv_vcf|||File||
|vcf_source|||[{'type': 'enum', 'symbols': ['cnvkit', 'cnvnator']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|size_filter|[tools/filter_sv_vcf_size.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_sv_vcf_size.cwl)|
|depth_filter|[tools/filter_sv_vcf_depth.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_sv_vcf_depth.cwl)|
|filtered_vcf_bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|filtered_vcf_index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
