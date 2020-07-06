
Documentation for gatk_haplotypecaller_iterator.cwl
===================================================


**This page is auto-generated. Do not edit.**
# Overview


scatter GATK HaplotypeCaller over intervals
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['^.bai']|
|emit_reference_confidence|||{'type': 'enum', 'symbols': ['NONE', 'BP_RESOLUTION', 'GVCF']}||
|gvcf_gq_bands|||string[]||
|intervals|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|dbsnp_vcf|||File?|['.tbi']|
|contamination_fraction|||string?||
|max_alternate_alleles|||int?||
|ploidy|||int?||
|variant_index_type|||['null', {'type': 'enum', 'symbols': ['DYNAMIC_SEEK', 'DYNAMIC_SIZE', 'LINEAR', 'INTERVAL']}]||
|variant_index_parameter|||string?||
|read_filter|||string?||
|output_prefix||an optional string to prepend to the output filename|string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|gvcf|||File[]|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|haplotype_caller|[tools/gatk_haplotype_caller.cwl](https://github.com/genome/analysis-workflows/wiki/tools_gatk_haplotype_caller.cwl)|
