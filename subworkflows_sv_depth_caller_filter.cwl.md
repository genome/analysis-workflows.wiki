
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
