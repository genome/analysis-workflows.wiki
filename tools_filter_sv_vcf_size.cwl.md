
Documentation for filter_sv_vcf_size.cwl
========================================


**This page is auto-generated. Do not edit.**
# Docker Requirement


mgibio/bcftools-cwl:1.12
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|input_vcf||vcf file to filter|File||
|output_vcf_name||output vcf file name|string?||
|sv_size||size in bp used for filtering|int?||
|size_method||method for size filtering|[{'type': 'enum', 'symbols': ['max_len', 'min_len']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_sv_vcf|||File||
