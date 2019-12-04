
Documentation for deeptools_bamcoverage.cwl
===========================================


**This page is auto-generated. Do not edit.**
# Overview


deepTools bamCoverage
# Docker Requirement


quay.io/biocontainers/deeptools:3.1.3--py35h470a237_0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|outfile_format|||{'type': 'enum', 'symbols': ['bigwig', 'bedgraph']}||
|scale_factor|||float?||
|filter_rna_strand|||['null', {'type': 'enum', 'symbols': ['forward', 'reverse']}]||
|bin_size|||int?||
|region|||string?||
|blacklist_file|||File?||
|verbose|||boolean?||
|effective_genome_size|||long?||
|normalize_using|||{'type': 'enum', 'symbols': ['RPKM', 'CPM', 'BPM', 'RPGC', 'None']}||
|exact_scaling|||boolean?||
|ignore_for_normalization|||['null', {'type': 'array', 'items': 'string'}]||
|skip_non_covered_regions|||boolean?||
|smooth_length|||int?||
|extend_reads|||boolean?||
|ignore_duplicates|||boolean?||
|min_mapping_quality|||int?||
|center_reads|||boolean?||
|sam_flag_include|||int?||
|sam_flag_exclude|||int?||
|min_fragment_length|||int?||
|max_fragment_length|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|outfile|||File||
