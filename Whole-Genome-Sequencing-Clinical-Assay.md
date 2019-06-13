# Introduction

The Whole Genome Sequencing (WGS) Clinical Assay combines the [DNA Alignment](https://github.com/genome/analysis-workflows/wiki/DNA-Alignment), [WGS Quality Control](https://github.com/genome/analysis-workflows/wiki/WGS-Quality-Control), [Germline SNVs and small Indels](https://github.com/genome/analysis-workflows/wiki/Germline-SNVs-and-small-Indels), and [Single Sample SVs](https://github.com/genome/analysis-workflows/wiki/Single-Sample-SVs) workflows into one WGS pipeline. Please see each linked Wiki above for additional details regarding each subworkflow.

# Tutorials
## Command Line
Please see each subworkflow listed above for a command line tutorial that exemplifies each step that is run as part of the entire workflow.

## Workflow Definitions
The Common Workflow Language (CWL) definitions for the entire workflow are contained in the [Analysis Workflows](https://github.com/genome/analysis-workflows) GitHub repository. Specifically, the [germline_wgs.cwl](https://github.com/genome/analysis-workflows/blob/master/definitions/pipelines/germline_wgs.cwl) is the pipeline definition that will run the entire process including each subworkflow listed above.

### Steps
![WGS Germline Pipeline](https://raw.githubusercontent.com/wiki/genome/analysis-workflows/img/BGA-43_WGS_CLE_germline-pipeline_DRAFT-A.png)

### Inputs
| Name | Description | Example | Subworkflow |
|------|-------------|---------|-------------|
| annotate_coding_only ||| [Germline SNVs and small Indels](https://github.com/genome/analysis-workflows/wiki/Germline-SNVs-and-small-Indels) |
| bams |||✓|
| bqsr_intervals ||||
| cnvkit_diagram |Create an ideogram of copy ratios on chromosomes as a pdf|false||
| cnvkit_drop_low_coverage |Helps avoid false positive deletions in low quality tumor samples|false||
| cnvkit_male_reference |Use/assume a male reference|false||
| cnvkit_method |Sequencing protocol used|wgs||
| cnvkit_reference_cnn |A copy number reference file against which potential copy number variants will be evaluated||✓|
|cnvkit_scatter_plot |Create a whole genome copy ratio profile as a pdf scatter plot|||
|cnvkit_vcf_name |custom name to use for the cnvkit output vcf|||
|custom_clinvar_vcf ||||
| custom_gnomad_vcf ||||
| dbsnp_vcf |||✓|
| emit_reference_confidence || GVCF |✓|
| gvcf_gq_bands || NULL |✓|
| intervals || chr1 .. chr22, chrX, chrY |✓|
| known_indels |||✓|
| manta_call_regions ||||
| manta_non_wgs ||||
| manta_output_contigs ||||
| maximum_sv_pop_freq ||||
| merge_estimate_sv_distance || true |✓|
| merge_max_distance || 1000 |✓|
| merge_min_sv_size || 1 |✓|
| merge_min_svs |||✓|
| merge_same_strand || true |✓|
| merge_same_type || true |✓|
| merge_sv_pop_freq_db |||✓|
| mills |||✓|
| minimum_base_quality ||||
| minimum_mapping_quality ||||
| omni_vcf |||✓|
| per_base_intervals |||✓|
| per_target_intervals |||✓|
| picard_metric_accumulation_level |||✓|
| qc_intervals |||✓|
| readgroups |||✓|
| reference |||✓|
| smoove_exclude_regions ||||
| summary_intervals |||✓|
| sv_filter_interval_lists |||✓|
| sv_variants_to_table_fields || CHROM, POS, ID, REF, ALT, SVLEN, CHR2, END, POPFREQ_AF, POPFREQ_VarID, NSAMP ||
| sv_variants_to_table_genotype_fields || GT ||
| synonyms_file ||||
| variant_reporting_intervals |||✓|
| vep_cache_dir |Location of a local ensembl cache to be used by vep||✓|
| vep_ensembl_assembly |Which species assembly version vep should use| GRCh38 |✓|
| vep_ensembl_species |Which species vep should use|homo_sapiens|✓|
| vep_ensembl_version |Which ensembl release vep should use|95|✓|


### Outputs
|  Filename | Pipeline Step | Software | Description |
|-----------|---------------|----------|-------------|
| annotated.coding_variant_filtered.vcf.gz | | | |
| annotated.coding_variant_filtered.vcf.gz.tbi | | | |
| annotated.max_sv_pf_filtered.vcf | | | |
| annotated.vcf.gz | | | |
| annotated.vcf.gz.tbi | | | |
| annotated.vcf_summary.html | | | |
| candidateSmallIndels.vcf.gz | | | |
| candidateSmallIndels.vcf.gz.tbi | | | |
| candidateSV.vcf.gz | | | |
| candidateSV.vcf.gz.tbi | | | |
| chr##.g.vcf.gz | | | |
| chr##.g.vcf.gz.tbi | | | |
| final.AlignmentSummaryMetrics.txt | | | |
| final.antitargetcoverage.cnn | | | |
| final.bam.bigwig | | | |
| final.bam.flagstat | | | |
| final.bam.merged.NameSorted.mark_dups_metrics.txt | | | |
| final.base-clinvar-HsMetrics.txt | | | |
| final.base-clinvar-PerBaseCoverage.txt | | | |
| final.cnr | | | |
| final.cns | | | |
| final.cnvkit.vcf | | | |
| final.crai | | | |
| final.cram | | | |
| final.cram.crai | | | |
| final.InsertSizeHistogram.pdf | | | |
| final.InsertSizeMetrics.txt | | | |
| final.target-acmg_genes-HsMetrics.txt | | | |
| final.target-acmg_genes-PerTargetCoverage.txt | | | |
| final.targetcoverage.cnn | | | |
| final.target-gencode_exons-HsMetrics.txt | | | |
| final.target-gencode_exons-PerTargetCoverage.txt | | | |
| final.target-gencode_genes-HsMetrics.txt | | | |
| final.target-gencode_genes-PerTargetCoverage.txt | | | |
| final.VerifyBamId.depthSM | | | |
| final.VerifyBamId.selfSM | | | |
| GcBiasMetricsChart.pdf | | | |
| GcBiasMetricsSummary.txt | | | |
| GcBiasMetrics.txt | Alignment and QC | CollectGcBiasMetrics (Picard)  | See https://broadinstitute.github.io/picard/picard-metric-definitions.html#GcBiasMetrics  |
| intersect-acmg_genes.vcf.gz | | | |
| intersect-acmg_genes.vcf.gz.tbi | | | |
| intersect-gencode_exons.vcf.gz | | | |
| intersect-gencode_exons.vcf.gz.tbi | | | |
| intersect-gencode_genes.vcf.gz | | | |
| intersect-gencode_genes.vcf.gz.tbi | | | |
| select_variants.vcf.gz | | | |
| select_variants.vcf.gz.tbi | | | |
| sorted.vcf | | | |
| SV-smoove.genotyped.vcf.gz | | | |
| SV-smoove.genotyped.vcf.gz.csi | | | |
| tumorSV.vcf.gz | | | |
| tumorSV.vcf.gz.tbi | | | |
| variants.annotated.tsv | | | |
| WgsMetrics.txt | | | |



# Known Issues
This workflow currently only runs on Cromwell version 35 or lower. MGI users should use `registry.gsc.wustl.edu/apipe-builder/genome_perl_environment:7`