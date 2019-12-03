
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
|reference|||string||
|snps_vcf|||File?||
|sv_paired_count|||int?||
|sv_split_count|||int?||
|sv_vcf|||File||
|vcf_source|||[{'type': 'enum', 'symbols': ['manta', 'smoove']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||
