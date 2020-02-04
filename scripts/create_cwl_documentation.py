import requests
from requests.adapters import HTTPAdapter
import yaml
from collections import defaultdict
from mdutils.mdutils import MdUtils
import os
import sys
import glob

def main(args_input = sys.argv[1:]):
    filelist = generate_pipelines_and_subworkflows_documentation()
    generate_index_files(filelist)

def remove_existing_files(pattern):
    for f in glob.glob("{}_*.md".format(pattern)):
        os.remove(f)

def api_url():
    return "https://api.github.com/repos/genome/analysis-workflows/contents/definitions"

def get_file_list_of_folder(subfolder):
    s = requests.Session()
    s.mount("https://api.github.com", HTTPAdapter(max_retries=5))
    url = os.path.join(api_url(), subfolder)
    r = s.get(url)
    file_hashes = yaml.load(r.content, Loader=yaml.FullLoader)
    if isinstance(file_hashes, list) and isinstance(file_hashes[0], dict) and 'name' in file_hashes[0] and 'download_url' in file_hashes[0]:
        return map(lambda file_hash : (file_hash['name'], file_hash['download_url']), file_hashes)
    else:
        raise Exception("Unexpected return value for https://api.github.com/{}: {}".format(url, file_hashes))

def parse_file(file_url):
    s = requests.Session()
    s.mount("https://api.github.com", HTTPAdapter(max_retries=5))
    r = s.get(file_url)
    return yaml.load(r.content, Loader=yaml.FullLoader)

def generate_pipelines_and_subworkflows_documentation():
    filelist = {'pipelines': [], 'subworkflows': [], 'tools': []}
    for subfolder in filelist.keys():
        remove_existing_files(subfolder)

        for (filename, file_url) in get_file_list_of_folder(subfolder):
            if not filename.endswith('.cwl'):
                continue

            content = parse_file(file_url)

            output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "{}_{}".format(subfolder, filename))
            mdFile = MdUtils(file_name=output_file, title='Documentation for {}'.format(filename))

            mdFile.new_paragraph("**This page is auto-generated. Do not edit.**")

            if 'label' in content:
                mdFile.new_header(level=1, title="Overview")
                mdFile.new_paragraph(content['label'])
                label = content['label']
            else:
                label = ""

            if 'doc' in content:
                mdFile.new_header(level=1, title="Introduction")
                mdFile.new_paragraph(content['doc'])

            if subfolder == 'tools':
                docker_requirement = generate_docker_requirement_documentation(content, mdFile)
            else:
                docker_requirement = ""

            generate_inputs_table(content, mdFile)
            generate_outputs_table(content, mdFile)

            if subfolder != 'tools':
                generate_steps_table(content, mdFile, subfolder)

            mdFile.create_md_file()
            filelist[subfolder].append((filename, label, docker_requirement))
    return filelist

def generate_docker_requirement_documentation(content, mdFile):
    requirements = content['requirements']
    docker_requirement = ""
    if type(requirements) == list:
        docker_requirements = list(filter(lambda requirement: requirement['class'] == 'DockerRequirement', requirements))
        if len(docker_requirements) > 0:
            docker_requirement = docker_requirements[0]['dockerPull']
    elif type(requirements) == dict:
        if 'DockerRequirement' in requirements:
            docker_requirement = requirements['DockerRequirement']['dockerPull']

    if docker_requirement != "":
        mdFile.new_header(level=1, title="Docker Requirement")
        mdFile.new_paragraph(docker_requirement)
    return docker_requirement

def generate_inputs_table(content, mdFile):
    mdFile.new_header(level=1, title="Inputs")
    input_docs = ["Name", "Label", "Description", "Type", "Secondary Files"]
    column_length = len(input_docs)
    for (input_name, definitions) in content['inputs'].items():
        try:
            definitions = defaultdict(lambda: "", definitions)
        except:
            input_type = definitions
            definitions = defaultdict(lambda: "")
            definitions['type'] = input_type
        docs = definitions['doc'].replace("\n", " ")
        input_docs.extend([input_name, definitions['label'], docs, str(definitions['type']), str(definitions['secondaryFiles'])])
    mdFile.new_table(columns=column_length, rows=int(len(input_docs)/column_length), text=input_docs, text_align="left")

def generate_outputs_table(content, mdFile):
    mdFile.new_header(level=1, title="Outputs")
    output_docs = ["Name", "Label", "Description", "Type", "Secondary Files"]
    column_length = len(output_docs)
    for (output_name, definitions) in content['outputs'].items():
        definitions = defaultdict(lambda: "", definitions)
        docs = definitions['doc'].replace("\n", " ")
        output_docs.extend([output_name, definitions['label'], docs, str(definitions['type']), str(definitions['secondaryFiles'])])
    mdFile.new_table(columns=column_length, rows=int(len(output_docs)/column_length), text=output_docs, text_align="left")

def generate_steps_table(content, mdFile, subfolder):
    mdFile.new_header(level=1, title="Steps")
    steps_docs = ["Name", "CWL Run"]
    column_length = len(steps_docs)
    for (output_name, definitions) in content['steps'].items():
        cwl = definitions['run']
        if type(cwl) == str:
            parts = cwl.split("/")
            if len(parts) == 1:
                target_folder = subfolder
            elif len(parts) == 3:
                target_folder = parts[1]
                cwl = parts[2]
            else:
                raise Exception("run target {} of step {} cannot be parsed".format(cwl, output_name))
            cwl_path = os.path.join(target_folder, cwl)
            documentation_filename = "{}_{}".format(target_folder, cwl)
            documentation_filepath = os.path.join("https://github.com/genome/analysis-workflows/wiki/", documentation_filename)
            steps_docs.extend([output_name, "[{}]({})".format(cwl_path, documentation_filepath)])
        else:
            steps_docs.extend([output_name, ""])
    mdFile.new_table(columns=column_length, rows=int(len(steps_docs)/column_length), text=steps_docs, text_align="left")

def generate_index_files(filelist):
    for (subfolder, files) in filelist.items():
        mdFile = MdUtils(file_name=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", subfolder), title='List of {} CWLs'.format(subfolder))

        mdFile.new_paragraph("**This list is auto-generated. Do not edit.**")
        mdFile.new_paragraph()

        if subfolder == 'tools':
            cwl_list = ["CWL", "Description", "Docker Requirement"]
        else:
            cwl_list = ["CWL", "Description"]
        column_length = len(cwl_list)
        for (filename, description, docker_requirement) in files:
            documentation_filename = "{}_{}".format(subfolder, filename.replace(".md", ""))
            documentation_filepath = os.path.join("https://github.com/genome/analysis-workflows/wiki/", documentation_filename)
            cwl_list.extend(["[{}]({})".format(filename, documentation_filepath), description])
            if subfolder == 'tools':
                cwl_list.append(docker_requirement)
        mdFile.new_table(columns=column_length, rows=int(len(cwl_list)/column_length), text=cwl_list, text_align="left")

        mdFile.create_md_file()

if __name__ == '__main__':
    main()
