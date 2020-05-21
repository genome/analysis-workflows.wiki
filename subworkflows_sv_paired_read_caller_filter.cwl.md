
Documentation for sv_paired_read_caller_filter.cwl
==================================================


**This page is auto-generated. Do not edit.**
# Overview


Filter single sample sv vcf from paired read callers(Manta/Smoove)
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|abundance_percentage|||double?||
|bam|||File||
|deletion_depth|||double?||
|duplication_depth|||double?||
|output_vcf_name|||string?||
|reference|||['string', 'File']|['.fai', '^.dict']|
|snps_vcf|||File?||
|sv_paired_count|||int?||
|sv_split_count|||int?||
|sv_vcf|||File||
|vcf_source|||[{'type': 'enum', 'symbols': ['manta', 'smoove']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|read_support_filter|[tools/filter_sv_vcf_read_support.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_sv_vcf_read_support.cwl)|
|duphold_annotate|[tools/duphold.cwl](https://github.com/genome/analysis-workflows/wiki/tools_duphold.cwl)|
|depth_filter|[tools/filter_sv_vcf_depth.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_sv_vcf_depth.cwl)|
|filtered_vcf_bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|filtered_vcf_index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
