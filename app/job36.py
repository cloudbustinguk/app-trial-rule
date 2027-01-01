import subprocess


def convert(name):
    subprocess.run('soffice --convert-to pdf ' + name, shell=True, check=True)
