
Documentation for filter_sv_vcf_read_support.cwl
================================================


**This page is auto-generated. Do not edit.**
# Docker Requirement


mgibio/bcftools-cwl:1.12
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|abundance_percentage||required alternate read abundance percentage to pass|double?||
|input_vcf||vcf file to filter|File||
|output_vcf_name||output vcf file name|string?||
|paired_count||number of alternate paired reads support needed to pass|int?||
|split_count||if present in variant, number of alternate split reads support needed to pass|int?||
|vcf_source||source caller of the vcf input file|[{'type': 'enum', 'symbols': ['manta', 'smoove']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_sv_vcf|||File||
