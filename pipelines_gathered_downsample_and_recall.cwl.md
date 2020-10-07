
Documentation for gathered_downsample_and_recall.cwl
====================================================


**This page is auto-generated. Do not edit.**
# Overview


Gathered Downsample and HaplotypeCaller
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference||The reference that was used for the already-completed alignments|['string', 'File']||
|crams_to_downsample|||{'type': 'array', 'items': {'type': 'record', 'name': 'crams', 'fields': {'cram': {'type': 'File'}, 'downsample_ratio': {'type': 'float', 'doc': 'the downsample ratio to use when reprocessing this CRAM'}, 'contamination': {'type': 'float', 'doc': 'contamination score to pass to HaplotypeCaller'}}}}||
|downsample_strategy|||['null', {'type': 'enum', 'symbols': ['HighAccuracy', 'ConstantMemory', 'Chained']}]||
|downsample_seed|||int?||
|emit_reference_confidence|||{'type': 'enum', 'symbols': ['NONE', 'BP_RESOLUTION', 'GVCF']}||
|max_alternate_alleles|||int?||
|variant_index_type|||['null', {'type': 'enum', 'symbols': ['DYNAMIC_SEEK', 'DYNAMIC_SIZE', 'LINEAR', 'INTERVAL']}]||
|variant_index_parameter|||string?||
|read_filter|||string?||
|intervals||arrays of intervals to use in each individual run of the haplotypecaller|{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|qc_minimum_mapping_quality|||int||
|qc_minimum_base_quality|||int||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|result_directories|||Directory[]||

# Steps

|Name|CWL Run|
| :--- | :--- |
|downsample_and_recall|[pipelines/downsample_and_recall.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_downsample_and_recall.cwl)|
|join_results||
|gather_results|[tools/gather_to_sub_directory.cwl](https://github.com/genome/analysis-workflows/wiki/tools_gather_to_sub_directory.cwl)|
