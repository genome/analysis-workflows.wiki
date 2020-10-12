
Documentation for immuno.cwl
============================


**This page is auto-generated. Do not edit.**
# Overview


Immunotherapy Workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference_index|||File|['.1.ht2', '.2.ht2', '.3.ht2', '.4.ht2', '.5.ht2', '.6.ht2', '.7.ht2', '.8.ht2']|
|reference_annotation|||File||
|rna_bams|||File[]||
|rna_readgroups|||string[]||
|read_group_fields|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|sample_name|||string||
|trimming_adapters|||File||
|trimming_adapter_trim_end|||string||
|trimming_adapter_min_overlap|||int||
|trimming_max_uncalled|||int||
|trimming_min_readlength|||int||
|kallisto_index|||File||
|gene_transcript_lookup_table|||File||
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||
|refFlat|||File||
|ribosomal_intervals|||File?||
|reference|reference: Reference fasta file for a desired assembly|reference contains the nucleotide sequence for a given assembly (hg37, hg38, etc.) in fasta format for the entire genome. This is what reads will be aligned to. Appropriate files can be found on ensembl at https://ensembl.org/info/data/ftp/index.html When providing the reference secondary files corresponding to reference indices must be located in the same directory as the reference itself. These files can be created with samtools index, bwa index, and picard CreateSequenceDictionary. |['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|tumor_sequence|tumor_sequence: file specifying the location of MT sequencing data|tumor_sequence is a data structure described in sequence_data.yml used to pass information regarding sequencing data for single sample (i.e. fastq files). If more than one fastq file exist for a sample, as in the case for multiple instrument data, the sequence tag is simply repeated with the additional data (see example input file). Note that in the @RG field ID and SM are required. |../types/sequence_data.yml#sequence_data[]||
|tumor_name|tumor_name: String specifying the name of the MT sample|tumor_name provides a string for what the MT sample will be referred to in the various outputs, for exmaple the VCF files. |string?||
|normal_sequence|normal_sequence: file specifying the location of WT sequencing data|normal_sequence is a data structure described in sequence_data.yml used to pass information regarding sequencing data for single sample (i.e. fastq files). If more than one fastq file exist for a sample, as in the case for multiple instrument data, the sequence tag is simply repeated with the additional data (see example input file). Note that in the @RG field ID and SM are required. |../types/sequence_data.yml#sequence_data[]||
|normal_name|normal_name: String specifying the name of the WT sample|normal_name provides a string for what the WT sample will be referred to in the various outputs, for exmaple the VCF files. |string?||
|mills|mills: File specifying common polymorphic indels from mills et al.|mills provides known polymorphic indels recommended by GATK for a variety of tools including the BaseRecalibrator. This file is part of the GATK resource bundle available at http://www.broadinstitute.org/gatk/guide/article?id=1213 Essentially it is a list of known indels originally discovered by mill et al. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1557762/ File should be in vcf format, and tabix indexed. |File|['.tbi']|
|known_indels|known_indels: File specifying common polymorphic indels from 1000G|known_indels provides known indels reecommended by GATK for a variety of tools including the BaseRecalibrator. This file is part of the GATK resource bundle available at http://www.broadinstitute.org/gatk/guide/article?id=1213 Essintially it is a list of known indels from 1000 Genomes Phase I indel calls. File should be in vcf format, and tabix indexed. |File|['.tbi']|
|dbsnp_vcf|dbsnp_vcf: File specifying common polymorphic indels from dbSNP|dbsnp_vcf provides known indels reecommended by GATK for a variety of tools including the BaseRecalibrator. This file is part of the GATK resource bundle available at http://www.broadinstitute.org/gatk/guide/article?id=1213 Essintially it is a list of known indels from dbSNP. File should be in vcf format, and tabix indexed. |File|['.tbi']|
|bqsr_intervals|bqsr_intervals: Array of strings specifying regions for base quality score recalibration|bqsr_intervals provides an array of genomic intervals for which to apply GATK base quality score recalibrations. Typically intervals are given for the entire chromosome (i.e. chr1, chr2, etc.), these names should match the format in the reference file. |string[]||
|bait_intervals|bait_intervals: interval_list file of baits used in the sequencing experiment|bait_intervals is an interval_list corresponding to the baits used in sequencing reagent. These are essentially coordinates for regions you were able to design probes for in the reagent. Typically the reagent provider has this information available in bed format and it can be converted to an interval_list with Picard BedToIntervalList. AstraZeneca also maintains a repo of baits for common sequencing reagents available at https://github.com/AstraZeneca-NGS/reference_data |File||
|target_intervals|target_intervals: interval_list file of targets used in the sequencing experiment|target_intervals is an interval_list corresponding to the targets for the capture reagent. BED files with this information can be converted to interval_lists with Picard BedToIntervalList. In general for a WES exome reagent bait_intervals and target_intervals are the same. |File||
|target_interval_padding|target_interval_padding: number of bp flanking each target region in which to allow variant calls|The effective coverage of capture products generally extends out beyond the actual regions targeted. This parameter allows variants to be called in these wingspan regions, extending this many base pairs from each side of the target regions. |int||
|per_base_intervals|||../types/labelled_file.yml#labelled_file[]||
|per_target_intervals|||../types/labelled_file.yml#labelled_file[]||
|summary_intervals|||../types/labelled_file.yml#labelled_file[]||
|omni_vcf|||File|['.tbi']|
|picard_metric_accumulation_level|||string||
|qc_minimum_mapping_quality|||int?||
|qc_minimum_base_quality|||int?||
|strelka_cpu_reserved|||int?||
|scatter_count||scatters each supported variant detector (varscan, pindel, mutect) into this many parallel jobs|int||
|mutect_artifact_detection_mode|||boolean||
|mutect_max_alt_allele_in_normal_fraction|||float?||
|mutect_max_alt_alleles_in_normal_count|||int?||
|varscan_strand_filter|||int?||
|varscan_min_coverage|||int?||
|varscan_min_var_freq|||float?||
|varscan_p_value|||float?||
|varscan_max_normal_freq|||float?||
|pindel_insert_size|||int||
|docm_vcf||Common mutations in cancer that will be genotyped and passed through into the merged VCF if they have even low-level evidence of a mutation (by default, marked with filter DOCM_ONLY)|File|['.tbi']|
|filter_docm_variants||Determines whether variants found only via genotyping of DOCM sites will be filtered (as DOCM_ONLY) or passed through as variant calls|boolean?||
|vep_cache_dir|||['string', 'Directory']||
|vep_ensembl_assembly||genome assembly to use in vep. Examples: GRCh38 or GRCm38|string||
|vep_ensembl_version||ensembl version - Must be present in the cache directory. Example: 95|string||
|vep_ensembl_species||ensembl species - Must be present in the cache directory. Examples: homo_sapiens or mus_musculus|string||
|synonyms_file|||File?||
|annotate_coding_only|||boolean?||
|vep_pick|||['null', {'type': 'enum', 'symbols': ['pick', 'flag_pick', 'pick_allele', 'per_gene', 'pick_allele_gene', 'flag_pick_allele', 'flag_pick_allele_gene']}]||
|cle_vcf_filter|||boolean||
|variants_to_table_fields|||string[]||
|variants_to_table_genotype_fields|||string[]||
|vep_to_table_fields|||string[]||
|vep_custom_annotations||custom type, check types directory for input format|../types/vep_custom_annotation.yml#vep_custom_annotation[]||
|manta_call_regions|||File?|['.tbi']|
|manta_non_wgs|||boolean?||
|manta_output_contigs|||boolean?||
|somalier_vcf|||File||
|known_variants||Previously discovered variants to be flagged in this pipelines's output vcf|File?|['.tbi']|
|emit_reference_confidence|||{'type': 'enum', 'symbols': ['NONE', 'BP_RESOLUTION', 'GVCF']}||
|gvcf_gq_bands|||string[]||
|gatk_haplotypecaller_intervals|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|ploidy|||int?||
|optitype_name|||string?||
|reference_dict|||File||
|clinical_mhc_classI_alleles|Clinical HLA typing results, limited to MHC Class I alleles; element format: HLA-X*01:02[/HLA-X...]|used to provide clinical HLA typing results in the format HLA-X*01:02[/HLA-X...] when available.|string[]?||
|clinical_mhc_classII_alleles|Clinical HLA typing results, limited to MHC Class II alleles|used to provide clinical HLA typing results; separated from class I due to nomenclature inconsistencies|string[]?||
|readcount_minimum_base_quality|||int?||
|readcount_minimum_mapping_quality|||int?||
|prediction_algorithms|||string[]||
|epitope_lengths|||int[]?||
|binding_threshold|||int?||
|allele_specific_binding_thresholds|||boolean?||
|minimum_fold_change|||float?||
|peptide_sequence_length|||int?||
|top_score_metric|||['null', {'type': 'enum', 'symbols': ['lowest', 'median']}]||
|additional_report_columns|||['null', {'type': 'enum', 'symbols': ['sample_name']}]||
|fasta_size|||int?||
|downstream_sequence_length|||string?||
|exclude_nas|||boolean?||
|phased_proximal_variants_vcf|||File?|['.tbi']|
|maximum_transcript_support_level|||['null', {'type': 'enum', 'symbols': ['1', '2', '3', '4', '5']}]||
|normal_cov|||int?||
|tdna_cov|||int?||
|trna_cov|||int?||
|normal_vaf|||float?||
|tdna_vaf|||float?||
|trna_vaf|||float?||
|expn_val|||float?||
|net_chop_method|net_chop_method: NetChop prediction method to use ('cterm' for C term 3.0, '20s' for 20S 3.0)|net_chop_method is used to specify which NetChop prediction method to use ("cterm" for C term 3.0, "20s" for 20S 3.0). C-term 3.0 is trained with publicly available MHC class I ligands and the authors believe that is performs best in predicting the boundaries of CTL epitopes. 20S is trained with in vitro degradation data. |['null', {'type': 'enum', 'symbols': ['cterm', '20s']}]||
|net_chop_threshold|net_chop_threshold: NetChop prediction threshold|net_chop_threshold specifies the threshold to use for NetChop prediction; increasing the threshold results in better specificity, but worse sensitivity. |float?||
|netmhc_stab|netmhc_stab: sets an option whether to run  NetMHCStabPan or not|netmhc_stab sets an option that decides whether it will run NetMHCStabPan after all filtering and add stability predictions to predicted epitopes. |boolean?||
|pvacseq_threads|pvacseq_threads: Number of threads to use for parallelizing pvacseq prediction|pvacseq_threads specifies the number of threads to use for parallelizing peptide-MHC binding prediction calls. |int?||
|tumor_sample_name|tumor_sample_name: Name of the tumor sample|tumor_sample_name is the name of the tumor sample being processed. When processing a multi-sample VCF the sample name must be a sample ID in the input VCF #CHROM header line. |string||
|normal_sample_name|tumor_sample_name: Name of the normal sample|normal_sample_name is the name of the normal sample to use for phasing of germline variants. |string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|Sorted BAM from tumor RNA|Sorted BAM file of sequencing read alignments by HISAT2 with duplicate reads tagged |File|['.bai']|
|stringtie_transcript_gtf|Transcript GTF assembled from tumor RNA by StringTie|GTF file containing the transcripts assembled from the tumor RNA sample, created by StringTie |File||
|stringtie_gene_expression_tsv|Gene abundance table from tumor RNA by StringTie|Tab-delimited file containing gene abundances in FPKM and TPM, created by StringTie |File||
|transcript_abundance_tsv|Transcript-level abundance table by kallisto|Tab-delimited file containing transcript-level abundance estimates in TPM, created by kallisto |File||
|transcript_abundance_h5|Transcript-level abundance table in HDF5 format by kallisto|HDF5 binary file containing transcript-level abundance esimates, bootstrap estimate, and so on, created by kallisto |File||
|gene_abundance|Gene-level abundance output by tximport with kallisto output|Tab-delimited file containing the abundance estimates summarized in the gene level with kallisto output by Bioconductor tximport tool |File||
|metrics|RNA-seq Diagnosis/quality metrics from tumor RNA|RNA-seq Diagnosis/quality metrics showing the distribution of the bases within the transcripts, created by picard CollectRnaSeqMetrics tool |File||
|chart|Plot for RNA-seq diagnosis/quality metrics|PDF file for the plot of RNA sequencing coverage at the normalized position across transcript as RNA-seq diagnosis/quality metrics, created by picard CollectRnaSeqMetrics tool |File?||
|tumor_cram|Sorted CRAM from tumor DNA|Sorted CRAM file of sequencing read alignments by bwa-mem from a tumor DNA sample with duplicate reads tagged |File||
|tumor_mark_duplicates_metrics|Sequencing duplicate metrics from tumor DNA|Duplication metrics on duplicate sequencing reads from a tumor DNA sample, identified by picard MarkDuplicates tool |File||
|tumor_insert_size_metrics|Paired-end sequencing diagnosis/quality metrics from tumor DNA|Diagnosis/quality metrics including the insert size distribution and read orientation of the paired-end libraries from a tumor DNA sample |File||
|tumor_alignment_summary_metrics|Sequencign alignment summary from tumor DNA|Diagnosis/quality metrics summarizing the quality of sequencing read alignments from a tumor DNA sample, reported by the picard CollectAlignmentSummaryMetrics tool |File||
|tumor_hs_metrics|Sequencing coverage summary of target intervals from tumor DNA|Diagnosis/quality metrics specific for sequencing data generated through hybrid-selection (e.g. whole exome) from a tumor DNA sample, for example to assess target coverage of WES |File||
|tumor_per_target_coverage_metrics|Sequencing per-target coverage summary of target intervals from tumor DNA|Diagnosis/quality metrics showing detailed sequencing coverage per target interval (optional, 59 genes recommended by ACMG for clinical exome and genome sequencing for example) from a tumor DNA sample |File[]||
|tumor_per_target_hs_metrics|Sequencing coverage summary of target intervals from tumor DNA|Diagnosis/quality metrics for sequencing coverage for target intervals (optional, 59 genes recommended by ACMG for clinical exome and genome sequencing for example) from a tumor DNA sample |File[]||
|tumor_per_base_coverage_metrics|Sequencing per-base coverage summary at target sites from tumor DNA|Diagnosis/quality metrics showing detailed sequencing coverage per target site (optional, known variant sites of clinical significance from ClinVar for example) from a tumor DNA sample |File[]||
|tumor_per_base_hs_metrics|Sequencing coverage summary at target sites from tumor DNA|Diagnosis/quality metrics for sequencing coverage at target sites (optional, known variant sites of clinical significance from ClinVar for example) from a tumor DNA sample |File[]||
|tumor_summary_hs_metrics|||File[]||
|tumor_flagstats|Sequencing count metrics based on SAM FLAG field from tumor sample|Summary with the count numbers of alignments for each FLAG type from a tumor DNA sample, including 13 categories based on the bit flags in the FLAG field |File||
|tumor_verify_bam_id_metrics|Sequencing quality assessment metric for tumor sample contamination|verifyBamID output files containing the contamination estimate in a tumor DNA sample, across all readGroups and per readGroup separately |File||
|tumor_verify_bam_id_depth|Sequencing quality assessment metric for tumor sample genotyping|verifyBamID output files showing the sequencing depth distribution at the marker positions from Omni genotype data with a tumor DNA sample, across all readGroups and per readGroup separately |File||
|normal_cram|Sorted CRAM from normal DNA|Sorted CRAM file of sequencing read alignments by bwa-mem from a normal DNA sample with duplicate reads tagged |File||
|normal_mark_duplicates_metrics|Sequencing duplicate metrics from normal DNA|Duplication metrics on duplicate sequencing reads from a normal DNA sample, identified by picard MarkDuplicates tool |File||
|normal_insert_size_metrics|Paired-end sequencing diagnosis/quality metrics from normal DNA|Diagnosis/quality metrics including the insert size distribution and read orientation of the paired-end libraries from a normal DNA sample |File||
|normal_alignment_summary_metrics|Sequencign alignment summary from normal DNA|Diagnosis/quality metrics summarizing the quality of sequencing read alignments from a normal DNA sample, reported by the picard CollectAlignmentSummaryMetrics tool |File||
|normal_hs_metrics|Sequencing coverage summary of target intervals from normal DNA|Diagnosis/quality metrics specific for sequencing data generated through hybrid-selection (e.g. whole exome) from a normal DNA sample, for example to assess target coverage |File||
|normal_per_target_coverage_metrics|Sequencing per-target coverage summary of target intervals from normal DNA|Diagnosis/quality metrics showing detailed sequencing coverage per target interval (optional, 59 genes recommended by ACMG for clinical exome and genome sequencing for example) from a normal DNA sample |File[]||
|normal_per_target_hs_metrics|Sequencing coverage summary of target intervals from normal DNA|Diagnosis/quality metrics for sequencing coverage for target intervals (optional, 59 genes recommended by ACMG for clinical exome and genome sequencing for example) from a normal DNA sample |File[]||
|normal_per_base_coverage_metrics|Sequencing per-base coverage summary at target sites from normal DNA|Diagnosis/quality metrics showing detailed sequencing coverage per target site (optional, known variant sites of clinical significance from ClinVar for example) from a normal DNA sample |File[]||
|normal_per_base_hs_metrics|Sequencing coverage summary at target sites from normal DNA|Diagnosis/quality metrics for sequencing coverage at target sites (optional, known variant sites of clinical significance from ClinVar for example) from a normal DNA sample |File[]||
|normal_summary_hs_metrics|||File[]||
|normal_flagstats|Sequencing count metrics based on SAM FLAG field from normal sample|Summary with the count numbers of alignments for each FLAG type from a normal DNA sample, including 13 categories based on the bit flags in the FLAG field |File||
|normal_verify_bam_id_metrics|Sequencing quality assessment metric for normal sample contamination|verifyBamID output files containing the contamination estimate in a normal DNA sample, across all readGroups and per readGroup separately |File||
|normal_verify_bam_id_depth|Sequencing quality assessment metric for normal sample genotyping|verifyBamID output files showing the sequencing depth distribution at the marker positions from Omni genotype data with a normal DNA sample, across all readGroups and per readGroup separately |File||
|mutect_unfiltered_vcf|||File|['.tbi']|
|mutect_filtered_vcf|||File|['.tbi']|
|strelka_unfiltered_vcf|||File|['.tbi']|
|strelka_filtered_vcf|||File|['.tbi']|
|varscan_unfiltered_vcf|||File|['.tbi']|
|varscan_filtered_vcf|||File|['.tbi']|
|pindel_unfiltered_vcf|||File|['.tbi']|
|pindel_filtered_vcf|||File|['.tbi']|
|docm_filtered_vcf|||File|['.tbi']|
|somatic_final_vcf|||File|['.tbi']|
|final_filtered_vcf|||File|['.tbi']|
|final_tsv|||File||
|somatic_vep_summary|||File||
|tumor_snv_bam_readcount_tsv|||File||
|tumor_indel_bam_readcount_tsv|||File||
|normal_snv_bam_readcount_tsv|||File||
|normal_indel_bam_readcount_tsv|||File||
|intervals_antitarget|||File?||
|intervals_target|||File?||
|normal_antitarget_coverage|||File||
|normal_target_coverage|||File||
|reference_coverage|||File?||
|cn_diagram|||File?||
|cn_scatter_plot|||File?||
|tumor_antitarget_coverage|||File||
|tumor_target_coverage|||File||
|tumor_bin_level_ratios|||File||
|tumor_segmented_ratios|||File||
|diploid_variants|||File?|['.tbi']|
|somatic_variants|||File?|['.tbi']|
|all_candidates|||File|['.tbi']|
|small_candidates|||File|['.tbi']|
|tumor_only_variants|||File?|['.tbi']|
|somalier_concordance_metrics|||File||
|somalier_concordance_statistics|||File||
|cram|||File||
|mark_duplicates_metrics|||File||
|insert_size_metrics|||File||
|insert_size_histogram|||File||
|alignment_summary_metrics|||File||
|hs_metrics|||File||
|per_target_coverage_metrics|||File[]||
|per_target_hs_metrics|||File[]||
|per_base_coverage_metrics|||File[]||
|per_base_hs_metrics|||File[]||
|summary_hs_metrics|||File[]||
|flagstats|||File||
|verify_bam_id_metrics|||File||
|verify_bam_id_depth|||File||
|germline_raw_vcf|||File|['.tbi']|
|germline_final_vcf|||File|['.tbi']|
|germline_filtered_vcf|||File|['.tbi']|
|germline_vep_summary|||File||
|optitype_tsv|||File||
|optitype_plot|||File||
|phased_vcf|||File|['.tbi']|
|allele_string|||string[]||
|consensus_alleles|||string[]||
|hla_call_files|||Directory||
|annotated_vcf|||File||
|annotated_tsv|||File||
|pvacseq_predictions|||Directory||

# Steps

|Name|CWL Run|
| :--- | :--- |
|rnaseq|[pipelines/rnaseq.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_rnaseq.cwl)|
|somatic|[pipelines/somatic_exome.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_somatic_exome.cwl)|
|germline|[pipelines/germline_exome_hla_typing.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_germline_exome_hla_typing.cwl)|
|phase_vcf|[subworkflows/phase_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_phase_vcf.cwl)|
|extract_alleles|[tools/extract_hla_alleles.cwl](https://github.com/genome/analysis-workflows/wiki/tools_extract_hla_alleles.cwl)|
|hla_consensus|[tools/hla_consensus.cwl](https://github.com/genome/analysis-workflows/wiki/tools_hla_consensus.cwl)|
|pvacseq|[subworkflows/pvacseq.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_pvacseq.cwl)|
