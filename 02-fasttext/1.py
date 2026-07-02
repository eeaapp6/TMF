import jieba
from config import Config

config = Config()

def preprocessing(path,devpath,is_char=True):

    with open(path,"r",encoding="utf-8") as f:

        lines = f.readlines()

    with open(devpath,"w",encoding="utf-8") as f:
        for line in lines:

            line = line.strip()

            if line=="":
                continue

            title,label = line.split("\t")

            if is_char:
                title = " ".join(list((title)))
            else:
                title =" ".join(list(jieba.lcut(title)))

        label = int(label)

        label_name = config.id2word[label]

        new_line = f"__label__{label_name} {title}"

        f.write(new_line+"\n")

