# -*- coding: utf-8 -*-
"""Conteúdo de SEO do Meu Conversor: textos por ferramenta e artigos do blog.

Para editar um texto, altere aqui: o app.py e os templates só leem este arquivo.
Cada ferramenta vira uma página própria (rota, <title>, descrição, canonical,
<h1>, conteúdo, FAQ e dados estruturados JSON-LD).
"""

PRIVACIDADE = (
    "Os arquivos são processados no servidor apenas durante a conversão e apagados "
    "em seguida. Não é preciso cadastro nem instalar nada."
)

# ---------------------------------------------------------------------------
# FERRAMENTAS  (a chave é o id do card no index.html)
# ---------------------------------------------------------------------------
FERRAMENTAS = {
    "imagem-pdf": {
        "rota": "/imagem-para-pdf-online",
        "nome": "Imagem para PDF",
        "titulo": "Imagem para PDF Online Grátis (JPG, PNG) | Meu Conversor",
        "descricao": "Converta uma ou várias imagens JPG, PNG, WEBP ou HEIC em um único PDF, grátis, sem cadastro e sem instalar nada.",
        "h1": "Converter imagem para PDF online",
        "lead": "Transforme fotos e imagens em um único arquivo PDF, uma imagem por página, na ordem em que você selecionar. Serve para enviar comprovantes, documentos fotografados e anexos que exigem PDF.",
        "passos": [
            "Clique na área de envio ou arraste suas imagens (JPG, PNG, WEBP, BMP ou HEIC).",
            "Selecione várias imagens de uma vez se quiser reuni-las em um só PDF.",
            "Clique em Converter Agora e o PDF é baixado automaticamente.",
        ],
        "usos": [
            "Enviar fotos de documentos (RG, CNH, comprovante de residência) em PDF único.",
            "Reunir comprovantes e recibos fotografados no celular em um só arquivo.",
            "Anexar imagens em sistemas e portais que só aceitam PDF.",
        ],
        "dicas": "Fotos tiradas em pé no celular costumam ter a rotação gravada nos metadados da imagem. O conversor lê essa informação e corrige a orientação, então a página não sai deitada. PNGs com fundo transparente ficam com fundo branco, em vez de preto.",
        "faq": [
            ("Posso juntar várias imagens em um PDF só?", "Sim. Selecione todas de uma vez: cada imagem vira uma página, na ordem de seleção."),
            ("Quais formatos de imagem são aceitos?", "JPG, JPEG, PNG, WEBP, BMP e HEIC (formato de fotos do iPhone)."),
            ("Há limite de tamanho?", "O limite é de 100 MB por envio, somando todos os arquivos."),
        ],
        "relacionadas": ["comprimir-pdf", "unir-pdf", "comprimir-imagem"],
        "guias": [
            ("/blog/foto-para-pdf.html", "Como converter fotos de documentos em PDF pelo celular"),
            ("/gestao-documentos", "Gestão de Documentos"),
        ],
        "keywords": "converter imagem em pdf, jpg para pdf, png para pdf, foto para pdf, imagem para pdf online",
    },
    "unir-pdf": {
        "rota": "/unir-pdf-online",
        "nome": "Unir PDFs",
        "titulo": "Unir PDF Online Grátis: Juntar PDFs em Um | Meu Conversor",
        "descricao": "Junte vários arquivos PDF em um único documento, grátis e sem cadastro. Ideal para contratos, notas fiscais e comprovantes.",
        "h1": "Unir PDF online: junte vários arquivos em um",
        "lead": "Combine dois ou mais PDFs em um único documento, mantendo o conteúdo original de cada página. Útil para montar processos, reunir comprovantes ou enviar tudo em um anexo só.",
        "passos": [
            "Clique na área de envio e selecione todos os PDFs que deseja juntar.",
            "Os arquivos são unidos na ordem em que foram selecionados.",
            "Clique em Unir PDFs e baixe o documento final.",
        ],
        "usos": [
            "Juntar várias notas fiscais ou boletos em um só arquivo para a contabilidade.",
            "Montar documentação para financiamento, cadastro ou licitação.",
            "Reunir contrato, anexos e comprovantes antes de enviar por e-mail.",
        ],
        "dicas": "A ordem final segue a ordem de seleção dos arquivos. Se precisar de outra sequência, renomeie os arquivos com números (01, 02, 03) e selecione-os em ordem. Depois de unir, use Comprimir PDF se o arquivo ficar grande demais para e-mail.",
        "faq": [
            ("Perde qualidade ao unir PDFs?", "Não. As páginas são copiadas como estão para o novo documento, sem reconversão."),
            ("Quantos PDFs posso unir?", "Não há limite de quantidade, apenas de tamanho: 100 MB por envio, somando todos os arquivos."),
            ("Consigo unir PDFs protegidos por senha?", "Não. Remova a senha antes de enviar."),
        ],
        "relacionadas": ["organizar-pdf", "dividir-pdf", "comprimir-pdf", "imagem-pdf"],
        "guias": [
            ("/blog/juntar-pdf.html", "Como juntar várias Notas Fiscais em um PDF"),
            ("/gestao-documentos", "Gestão de Documentos"),
            ("/guia-fechamento-contabil", "Fechamento Contábil"),
        ],
        "keywords": "unir pdf, juntar pdf, juntar pdfs online, combinar pdf, unir arquivos pdf",
    },
    "dividir-pdf": {
        "rota": "/dividir-pdf-online",
        "nome": "Dividir PDF",
        "titulo": "Dividir PDF Online Grátis: Separar Páginas | Meu Conversor",
        "descricao": "Separe um PDF em um arquivo por página e baixe tudo em ZIP. Grátis, sem cadastro e sem instalar programas.",
        "h1": "Dividir PDF online: uma página por arquivo",
        "lead": "Separe um PDF de várias páginas em documentos individuais. Cada página vira um PDF próprio e tudo é entregue em um único arquivo ZIP.",
        "passos": [
            "Envie o PDF que deseja dividir.",
            "Clique em Dividir PDF.",
            "Baixe o ZIP: dentro dele estão pagina_1.pdf, pagina_2.pdf e assim por diante.",
        ],
        "usos": [
            "Separar um lote de notas, holerites ou boletos digitalizados em um único PDF.",
            "Enviar apenas uma página específica de um documento longo.",
            "Organizar arquivos escaneados em páginas independentes.",
        ],
        "dicas": "Esta ferramenta gera sempre um arquivo por página. Se você precisa de um único PDF com apenas algumas páginas, use Organizar PDF para remover as demais e definir a ordem.",
        "faq": [
            ("Posso escolher quais páginas extrair?", "Aqui a divisão é de uma página por arquivo. Para ficar só com algumas em um único PDF, use Organizar PDF."),
            ("Como recebo os arquivos?", "Em um ZIP, com um PDF para cada página do original."),
            ("O PDF original é alterado?", "Não. Você recebe arquivos novos e o original permanece como estava."),
        ],
        "relacionadas": ["organizar-pdf", "unir-pdf", "comprimir-pdf", "pdf-imagem"],
        "guias": [
            ("/gestao-documentos", "Gestão de Documentos"),
        ],
        "keywords": "dividir pdf, separar pdf, separar páginas pdf, extrair páginas pdf, dividir pdf online",
    },
    "organizar-pdf": {
        "rota": "/organizar-pdf-online",
        "nome": "Organizar PDF",
        "titulo": "Organizar PDF Online: Mover e Remover Páginas | Meu Conversor",
        "descricao": "Mude a ordem das páginas de um PDF e remova as que não precisa, vendo as miniaturas. Grátis, sem cadastro e sem instalar programas.",
        "h1": "Organizar PDF online: mova e remova páginas",
        "lead": "Veja as páginas do seu PDF em miniaturas, coloque-as na ordem desejada, exclua as que não quer e baixe um novo arquivo.",
        "passos": [
            "Envie o PDF e aguarde as miniaturas das páginas aparecerem.",
            "Para mover uma página, arraste-a no computador ou use as setas.",
            "Para remover uma página, clique no X dela. Se errar, use Desfazer ou Restaurar original.",
            "Clique em Baixar PDF Organizado.",
        ],
        "usos": [
            "Excluir páginas em branco ou repetidas de um documento escaneado.",
            "Corrigir a ordem das páginas de um contrato ou processo digitalizado.",
            "Enviar apenas as páginas necessárias de um documento longo.",
        ],
        "dicas": "O novo arquivo sai com o nome organizado_ seguido do nome original, e o PDF que você enviou não é alterado. A ferramenta aceita PDFs de até 200 páginas e sem senha. No celular, use as setas para mudar a posição das páginas.",
        "faq": [
            ("Posso remover várias páginas do mesmo arquivo?", "Sim. Remova uma a uma na tela e baixe o PDF quando terminar: todas as remoções são aplicadas juntas."),
            ("Perde qualidade ao mudar a ordem das páginas?", "Não. As páginas não são convertidas em imagem; as miniaturas servem apenas para visualização."),
            ("Removi uma página por engano. E agora?", "Clique em Desfazer para voltar um passo ou em Restaurar original para recomeçar."),
        ],
        "relacionadas": ["unir-pdf", "dividir-pdf", "comprimir-pdf"],
        "guias": [
            ("/gestao-documentos", "Gestão de Documentos"),
        ],
        "keywords": "organizar pdf, reordenar páginas pdf, remover páginas pdf, excluir página pdf, mover páginas pdf",
    },
    "comprimir-pdf": {
        "rota": "/comprimir-pdf-online",
        "nome": "Comprimir PDF",
        "titulo": "Comprimir PDF Online Grátis: Diminuir PDF | Meu Conversor",
        "descricao": "Reduza o tamanho de arquivos PDF para enviar por e-mail ou WhatsApp. Grátis, sem cadastro e sem marca d'água.",
        "h1": "Comprimir PDF online: diminua o tamanho do arquivo",
        "lead": "Otimize a estrutura do seu PDF para ele ocupar menos espaço, sem alterar o texto nem o layout. Ajuda quando o arquivo é grande demais para anexar em e-mails ou portais.",
        "passos": [
            "Envie o PDF pesado.",
            "Clique em Comprimir PDF.",
            "Baixe o arquivo otimizado, que sai com o nome comprimido_ seguido do nome original.",
        ],
        "usos": [
            "Enviar documentos por e-mail com limite de anexo.",
            "Cumprir o limite de tamanho de portais e sistemas de cadastro.",
            "Economizar espaço ao arquivar documentos.",
        ],
        "dicas": "A compressão remove dados duplicados e não utilizados e compacta a estrutura do arquivo. O resultado depende do PDF: arquivos com muita redundância encolhem bastante, enquanto PDFs de imagens escaneadas ou já otimizados podem encolher pouco, porque as imagens em si não são reamostradas. Nesse caso, uma alternativa é gerar o PDF de novo a partir de imagens reduzidas, usando Reduzir Imagem e depois Imagem para PDF.",
        "faq": [
            ("O texto do PDF perde qualidade?", "Não. O conteúdo e o layout permanecem iguais; a otimização atua na estrutura do arquivo."),
            ("Quanto o arquivo vai diminuir?", "Depende do PDF. Alguns reduzem muito, outros pouco, principalmente os que já estão otimizados ou são feitos de imagens escaneadas."),
            ("Há marca d'água no arquivo final?", "Não."),
        ],
        "relacionadas": ["unir-pdf", "comprimir-imagem", "imagem-pdf"],
        "guias": [
            ("/blog/comprimir-pdf.html", "Como diminuir o tamanho de um PDF pesado"),
            ("/gestao-documentos", "Gestão de Documentos"),
        ],
        "keywords": "comprimir pdf, diminuir pdf, reduzir tamanho pdf, compactar pdf, comprimir pdf online grátis",
    },
    "pdf-imagem": {
        "rota": "/pdf-para-imagem-online",
        "nome": "PDF para Imagens",
        "titulo": "PDF para Imagem Online Grátis (PNG) | Meu Conversor",
        "descricao": "Converta cada página de um PDF em imagem PNG e baixe tudo em ZIP. Grátis, sem cadastro e sem instalar programas.",
        "h1": "PDF para imagem online: converta páginas em PNG",
        "lead": "Transforme cada página de um PDF em uma imagem PNG, reunidas em um arquivo ZIP. Útil para publicar páginas na web, inserir em apresentações ou compartilhar como imagem.",
        "passos": [
            "Envie o arquivo PDF.",
            "Clique em Extrair Imagens.",
            "Baixe o ZIP com uma imagem PNG por página (pagina_1.png, pagina_2.png…).",
        ],
        "usos": [
            "Usar uma página de PDF em slides, posts ou documentos.",
            "Compartilhar uma página como imagem em aplicativos de mensagem.",
            "Gerar miniaturas ou prévias de documentos.",
        ],
        "dicas": "As páginas são renderizadas em 150 DPI, uma boa resolução para tela e leitura. Isso significa que a página inteira vira imagem: o texto deixa de ser selecionável.",
        "faq": [
            ("Em que formato saem as imagens?", "PNG, com uma imagem para cada página do PDF, dentro de um ZIP."),
            ("Qual é a resolução?", "150 DPI."),
            ("Preciso instalar algum programa?", "Não, tudo é feito online."),
        ],
        "relacionadas": ["dividir-pdf", "imagem-pdf", "comprimir-pdf"],
        "keywords": "pdf para imagem, pdf para png, converter pdf em imagem, extrair imagens de pdf",
    },
    "xml-pdf": {
        "rota": "/xml-para-pdf-online",
        "nome": "XML para PDF (DANFE)",
        "titulo": "XML para PDF: Gerar DANFE da NF-e Grátis | Meu Conversor",
        "descricao": "Gere o DANFE em PDF a partir do XML da NF-e (modelo 55) para visualizar, imprimir e arquivar. Grátis e sem cadastro.",
        "h1": "XML para PDF: gerar o DANFE da NF-e",
        "lead": "Envie o XML da Nota Fiscal Eletrônica (modelo 55) e receba o DANFE em PDF, pronto para visualizar, imprimir ou arquivar. Evita depender de programas instalados para abrir o XML.",
        "passos": [
            "Envie o arquivo XML da NF-e (o mesmo que o fornecedor ou o seu sistema emitiu).",
            "Clique em Converter para PDF.",
            "Baixe o DANFE, nomeado com o número da nota.",
        ],
        "usos": [
            "Visualizar rapidamente uma nota recebida apenas em XML.",
            "Imprimir o DANFE para acompanhar a mercadoria ou para arquivo.",
            "Conferir itens, valores e impostos sem abrir o XML cru.",
        ],
        "dicas": "O XML é o documento fiscal com validade jurídica; o DANFE é a representação gráfica dele, feita para leitura e impressão. Por isso, guarde sempre o XML original (a legislação exige a guarda por prazo mínimo, em geral cinco anos; confirme com seu contador). A autenticidade da nota pode ser conferida pela chave de acesso de 44 dígitos no Portal Nacional da NF-e.",
        "faq": [
            ("O DANFE gerado substitui o XML?", "Não. O XML continua sendo o documento fiscal; o PDF serve para visualização, impressão e arquivo."),
            ("Funciona para qualquer NF-e?", "Foi feito para o XML da NF-e modelo 55. Para cupom fiscal de consumidor (NFC-e), use a ferramenta de cupom fiscal."),
            ("Meu XML fica salvo no site?", "Não. O arquivo é processado e descartado logo após a conversão."),
        ],
        "relacionadas": ["nfce-pdf", "xml-excel", "unir-pdf"],
        "guias": [
            ("/otimizacao-notas", "Otimização de Notas"),
            ("/guia-fechamento-contabil", "Fechamento Contábil"),
        ],
        "keywords": "xml para pdf, xml nfe para pdf, gerar danfe pelo xml, converter xml nota fiscal em pdf, danfe online",
    },
    "nfce-pdf": {
        "rota": "/xml-para-nfce-online",
        "nome": "XML para Cupom Fiscal (NFC-e)",
        "titulo": "XML NFC-e para PDF: Cupom Fiscal Grátis | Meu Conversor",
        "descricao": "Transforme o XML da NFC-e em um cupom fiscal em PDF no formato de bobina. Grátis, sem cadastro e sem instalar programas.",
        "h1": "XML NFC-e para PDF: gerar o cupom fiscal",
        "lead": "Converta o XML de uma Nota Fiscal de Consumidor Eletrônica (NFC-e) em um cupom fiscal em PDF, no formato de bobina. Útil para consultar, reimprimir ou arquivar uma venda a partir do arquivo XML.",
        "passos": [
            "Envie o arquivo XML da NFC-e.",
            "Clique em Gerar Cupom em PDF.",
            "Baixe o cupom em PDF, nomeado com o número da nota.",
        ],
        "usos": [
            "Reimprimir um cupom quando só o XML está disponível.",
            "Enviar ao cliente uma cópia do cupom em PDF.",
            "Arquivar vendas em formato de leitura fácil.",
        ],
        "dicas": "A NFC-e é a nota fiscal de varejo (venda ao consumidor final), diferente da NF-e modelo 55 usada entre empresas. Se o seu arquivo é uma NF-e, use a ferramenta XML para PDF (DANFE). Guarde sempre o XML original, que é o documento com validade fiscal.",
        "faq": [
            ("Qual a diferença entre NFC-e e NF-e?", "A NFC-e documenta vendas ao consumidor final no varejo; a NF-e modelo 55 é usada principalmente em operações entre empresas."),
            ("O PDF substitui o XML da nota?", "Não. O XML é o documento fiscal; o PDF é apenas uma representação para leitura e impressão."),
            ("Posso enviar o XML de qualquer estado?", "A NFC-e segue um padrão nacional, mas cada estado tem pequenas particularidades. Se o seu arquivo não converter, entre em contato informando o estado."),
        ],
        "relacionadas": ["xml-pdf", "xml-excel", "unir-pdf"],
        "guias": [
            ("/otimizacao-notas", "Otimização de Notas"),
        ],
        "keywords": "xml nfce para pdf, cupom fiscal xml, imprimir nfc-e, nfc-e pdf",
    },
    "xml-excel": {
        "rota": "/xml-para-excel-online",
        "nome": "XML para Excel",
        "titulo": "XML de NF-e para Excel Online Grátis (XLSX) | Meu Conversor",
        "descricao": "Converta XML de Nota Fiscal (NF-e e NFC-e) ou listas XML em planilha Excel (XLSX) com produtos, NCM, CFOP, valores e impostos. Grátis e sem cadastro.",
        "h1": "XML para Excel online: converta NF-e e XML em planilha XLSX",
        "lead": "Transforme o XML de Notas Fiscais Eletrônicas (NF-e e NFC-e) em uma planilha Excel (.xlsx). Você pode enviar vários XMLs de uma vez: todos os itens ficam na mesma planilha, e cada um vira uma linha com código, descrição, NCM, CFOP, quantidades, valores e impostos.",
        "passos": [
            "Envie um ou vários arquivos XML da NF-e, NFC-e ou exportação de sistema (até 200 por vez).",
            "Clique em Converter para Excel.",
            "Baixe e abra a planilha .xlsx no Excel, LibreOffice ou Google Planilhas.",
        ],
        "usos": [
            "Conferir itens, NCM, CFOP e impostos (ICMS, IPI, PIS e COFINS) de notas fiscais recebidas.",
            "Agilizar a conferência de estoque, compras e fechamento contábil sem digitação manual.",
            "Converter exportações de sistemas em XML para planilhas prontas para filtros e tabelas dinâmicas.",
        ],
        "dicas": "Para arquivos de NF-e (modelo 55) e NFC-e (modelo 65), o conversor cria uma linha para cada item da nota e repete os dados do cabeçalho (número, data, emitente, destinatário e chave de acesso), permitindo filtrar e somar valores direto no Excel. Ao enviar vários arquivos, a primeira coluna indica de qual XML veio cada linha. Arquivos inválidos e notas repetidas (mesma chave de acesso) são ignorados e listados na aba Avisos. Também funciona com XMLs genéricos em formato de lista de registros.",
        "faq": [
            ("Posso converter vários XMLs de uma vez?", "Sim, até 200 por conversão. Todos os itens vão para uma única planilha, com uma coluna que mostra o arquivo de origem. Se algum arquivo não puder ser lido, ele aparece na aba Avisos."),
            ("Funciona com o XML da nota fiscal (NF-e e NFC-e)?", "Sim. O conversor lê a estrutura oficial da SEFAZ e extrai todos os produtos, quantidades, valores unitários, totais e impostos em colunas organizadas."),
            ("Qual formato de planilha é gerado?", "XLSX, compatível com Microsoft Excel, LibreOffice Calc e Google Planilhas."),
            ("Meu arquivo fiscal fica armazenado no site?", "Não. Os arquivos são processados e descartados logo após gerar a planilha."),
        ],
        "relacionadas": ["xml-pdf", "nfce-pdf", "unir-pdf"],
        "guias": [
            ("/blog/como-abrir-xml-nota-fiscal.html", "Como abrir um arquivo XML de nota fiscal"),
            ("/guia-fechamento-contabil", "Fechamento Contábil"),
            ("/otimizacao-notas", "Otimização de Notas"),
        ],
        "keywords": "xml para excel, converter xml nfe para excel, xml nota fiscal para excel, converter xml em xlsx, xml para planilha online",
    },
    "comprimir-imagem": {
        "rota": "/reduzir-imagem-online",
        "nome": "Reduzir Imagem",
        "titulo": "Reduzir Tamanho de Imagem Online Grátis | Meu Conversor",
        "descricao": "Diminua o peso de fotos e imagens para enviar por e-mail ou subir em sistemas com limite de tamanho. Grátis e sem cadastro.",
        "h1": "Reduzir tamanho de imagem online",
        "lead": "Diminua o peso de fotos e imagens para enviar mais rápido por e-mail e aplicativos ou para cumprir limites de upload. Você pode enviar várias imagens de uma vez.",
        "passos": [
            "Envie uma ou várias imagens.",
            "Clique em Reduzir Tamanho.",
            "Com uma imagem, o download é um JPG reduzido; com várias, um ZIP com todas.",
        ],
        "usos": [
            "Anexar fotos em e-mails e formulários com limite de tamanho.",
            "Subir imagens em cadastros e sistemas que recusam arquivos grandes.",
            "Reduzir o peso de imagens para uso em sites.",
        ],
        "dicas": "As imagens são salvas como JPG com compressão média, o que reduz bastante o peso mantendo boa leitura visual. Como o resultado é JPG, PNGs transparentes ficam com fundo branco. A rotação das fotos de celular é corrigida automaticamente.",
        "faq": [
            ("Em que formato sai a imagem?", "JPG. Com várias imagens, elas vêm em um ZIP."),
            ("Perde qualidade?", "Há perda leve, típica da compressão JPG, mas a imagem continua adequada para visualização e envio."),
            ("Posso reduzir várias imagens de uma vez?", "Sim, e você recebe tudo em um ZIP."),
        ],
        "relacionadas": ["imagem-pdf", "comprimir-pdf", "pdf-imagem"],
        "keywords": "reduzir tamanho de imagem, diminuir foto, comprimir imagem online, reduzir jpg",
    },
    "word-pdf": {
        "rota": "/word-para-pdf-online",
        "nome": "Word para PDF",
        "titulo": "Word para PDF Online Grátis (DOCX) | Meu Conversor",
        "descricao": "Converta documentos Word (.docx) em PDF online, grátis e sem cadastro, mantendo textos, tabelas, imagens, listas e cores.",
        "h1": "Word para PDF online: converta DOCX em PDF",
        "lead": "Gere um PDF a partir de um documento Word (.docx) mantendo parágrafos, tabelas, imagens, listas, cores, cabeçalho e rodapé. Indicado para cartas, declarações, relatórios e escalas.",
        "passos": [
            "Envie o arquivo .docx.",
            "Clique em Converter para PDF.",
            "Baixe o PDF com o mesmo nome do documento.",
        ],
        "usos": [
            "Converter declarações, cartas, relatórios e documentos com tabelas em PDF.",
            "Enviar um documento sem risco de alteração acidental do texto.",
            "Gerar rapidamente uma versão em PDF sem abrir o Word.",
        ],
        "dicas": "Esta ferramenta lê o documento e monta um PDF novo, reproduzindo parágrafos, tabelas, imagens, listas, negrito, itálico, cores, cabeçalho e rodapé. As fontes são substituídas por equivalentes (Times, Helvetica ou Courier), então o espaçamento pode variar um pouco. Elementos avançados, como equações, gráficos, colunas e formas flutuantes, podem não sair idênticos. Para esse tipo de layout, prefira exportar como PDF pelo próprio Word (Arquivo > Salvar como > PDF).",
        "faq": [
            ("A formatação do Word é mantida?", "Em grande parte, sim: tabelas, imagens, listas, negrito, itálico, cores, cabeçalho e rodapé são reproduzidos. As fontes são trocadas por equivalentes, e elementos avançados como equações, gráficos e colunas podem diferir."),
            ("Aceita .doc antigo?", "Apenas arquivos .docx."),
            ("Quando devo usar outra opção?", "Se o documento tem layout muito elaborado (colunas, gráficos, formas, equações) ou exige fidelidade exata de fontes, exporte para PDF pelo próprio Word."),
        ],
        "relacionadas": ["imagem-pdf", "unir-pdf", "comprimir-pdf"],
        "keywords": "word para pdf, docx para pdf, converter word em pdf, doc para pdf online",
    },
}

# ---------------------------------------------------------------------------
# ARTIGOS DE BLOG (rota: /blog/<slug>.html)
# ---------------------------------------------------------------------------
ARTIGOS = {
    "xml-nfe-para-pdf-danfe": {
        "titulo": "Como converter o XML da NF-e em PDF (DANFE) | Meu Conversor",
        "descricao": "Passo a passo para transformar o XML da nota fiscal eletrônica em DANFE em PDF, e entenda a diferença entre XML e DANFE.",
        "h1": "Como converter o XML da NF-e em PDF (DANFE)",
        "resumo": "O que é o DANFE, por que o XML não é legível e como gerar o PDF em poucos cliques.",
        "ferramenta": "xml-pdf",
        "secoes": [
            ("O que é o XML da NF-e e o que é o DANFE", [
                "Quando uma empresa emite uma Nota Fiscal Eletrônica (NF-e, modelo 55), o documento fiscal em si é um arquivo XML. É ele que tem validade jurídica e que é autorizado pela SEFAZ.",
                "O DANFE (Documento Auxiliar da Nota Fiscal Eletrônica) é a representação gráfica desse XML, organizada para leitura e impressão. Ele acompanha a mercadoria e facilita a conferência, mas não substitui o XML.",
            ]),
            ("Como gerar o DANFE a partir do XML", [
                "Se você recebeu a nota só em XML e precisa ler ou imprimir, o caminho é gerar o DANFE em PDF:",
                ["Acesse a ferramenta XML para PDF do Meu Conversor.", "Envie o arquivo XML da NF-e.", "Clique em Converter para PDF e baixe o DANFE."],
            ]),
            ("Como conferir se a nota é autêntica", [
                "Toda NF-e tem uma chave de acesso de 44 dígitos. Com ela, você consulta a situação da nota no Portal Nacional da NF-e (nfe.fazenda.gov.br) e confirma se foi autorizada. Faça essa consulta quando for dar entrada em mercadoria ou escriturar a nota.",
            ]),
            ("Por quanto tempo guardar o XML", [
                "A legislação tributária exige a guarda do XML por prazo mínimo, em geral de cinco anos. Guarde sempre o arquivo original, e não apenas o PDF. Para detalhes do seu caso, confirme com seu contador.",
            ]),
        ],
        "faq": [
            ("DANFE e XML são a mesma coisa?", "Não. O XML é o documento fiscal; o DANFE é a representação gráfica para leitura e impressão."),
            ("Posso apagar o XML depois de ter o PDF?", "Não é recomendado. O XML precisa ser guardado pelo prazo legal."),
        ],
    },
    "como-abrir-xml-nota-fiscal": {
        "titulo": "Como abrir arquivo XML de nota fiscal (NF-e) no PC e no celular | Meu Conversor",
        "descricao": "Passo a passo para abrir e ler o XML de uma nota fiscal no computador, no Excel e no celular, e como encontrar valor, data e itens dentro dele.",
        "h1": "Como abrir um arquivo XML de nota fiscal",
        "resumo": "Formas de abrir o XML no computador, no Excel e no celular, e como encontrar os dados principais da nota.",
        "ferramenta": "xml-pdf",
        "secoes": [
            ("O que é o arquivo XML da nota fiscal", [
                "O XML é o documento fiscal eletrônico em si. Ele guarda todos os dados da nota (emitente, destinatário, itens, valores e impostos) em um formato feito para sistemas trocarem informações. Por isso, aberto em um editor de texto, aparece como uma sequência de campos entre sinais de menor e maior, sem o layout de nota que as pessoas esperam ler.",
                "O nome do arquivo costuma conter a chave de acesso, um número de 44 dígitos, e termina em .xml.",
            ]),
            ("Como abrir o XML no computador", [
                ["Navegador: clique com o botão direito no arquivo, escolha Abrir com e selecione o Chrome, o Edge ou o Firefox. Também dá para arrastar o arquivo para uma aba aberta. O navegador mostra a estrutura organizada em níveis.", "Bloco de Notas: clique com o botão direito, escolha Abrir com e depois Bloco de Notas. Serve para conferir valores, mas é difícil de ler.", "Conversão para PDF: gera o DANFE, com o layout de nota. É a forma mais fácil de ler e imprimir."],
            ]),
            ("Como abrir o XML no Excel", [
                "Há duas formas. Na primeira, você usa o próprio Excel: nas versões mais recentes (2016, 2019 e Microsoft 365), vá em Dados, Obter Dados, Do Arquivo, Do XML e escolha o arquivo. Como o XML de nota fiscal tem vários níveis, o Excel abre o Editor do Power Query, e pode ser preciso expandir as tabelas para chegar aos itens, o que dá trabalho. Em versões mais antigas, o nome do menu muda. Na segunda, você usa a ferramenta XML para Excel do Meu Conversor, que cria uma planilha com uma linha por item da nota e já traz número, data, emitente, NCM, CFOP, valores e impostos.",
                "Você também pode enviar vários XMLs de uma vez e receber tudo em uma única planilha.",
            ]),
            ("Como abrir o XML no celular", [
                "Muitos celulares não têm um aplicativo padrão para abrir XML, e o arquivo pode aparecer como texto ilegível ou nem abrir. O jeito mais prático é converter o XML em PDF pelo navegador do celular: abra a ferramenta XML para PDF, envie o arquivo recebido e baixe o DANFE.",
            ]),
            ("Onde encontrar os dados dentro do XML", [
                "Se você abriu o arquivo em um navegador ou no Bloco de Notas, procure estes campos:",
                ["nNF: número da nota.", "dhEmi: data e hora de emissão.", "xNome: nome do emitente (dentro de emit) ou do destinatário (dentro de dest).", "vNF: valor total da nota.", "chNFe: chave de acesso, de 44 dígitos.", "xProd, qCom e vProd: descrição, quantidade e valor de cada produto."],
            ]),
            ("Quando converter para PDF ou para planilha", [
                "Para ler, conferir e imprimir uma nota, converta o XML em DANFE (PDF). Se o arquivo for de NFC-e (cupom de varejo), use a ferramenta de cupom fiscal. Para analisar itens, valores e impostos, use a ferramenta XML para Excel: cada item da NF-e ou da NFC-e vira uma linha da planilha.",
            ]),
            ("Cuidados ao receber XML por e-mail", [
                "Confirme o remetente antes de abrir qualquer anexo e confira a chave de acesso da nota no portal da SEFAZ. Não renomeie nem edite o XML original: qualquer alteração invalida a assinatura digital. Guarde sempre o XML original, e não apenas o PDF.",
            ]),
        ],
        "faq": [
            ("Preciso instalar algum programa para abrir XML?", "Não. O navegador abre o arquivo, e a conversão para PDF ou Excel é feita online."),
            ("Qual programa abre o XML de nota fiscal?", "Navegador, Bloco de Notas e Excel abrem o arquivo. Para ler no formato de nota, converta em DANFE (PDF)."),
            ("Como ler o XML da NF-e sem entender de código?", "Converta o arquivo em PDF para ver o DANFE, ou em planilha para ver os itens em linhas e colunas."),
            ("Como abrir o XML da nota no celular?", "Converta o arquivo em PDF pelo navegador do celular e abra o DANFE gerado."),
            ("Editar o XML invalida a nota?", "Sim. Alterações quebram a assinatura digital do documento."),
        ],
    },
    "abrir-xml-nota-fiscal-no-celular": {
        "titulo": "Como abrir XML de nota fiscal no celular (ver a NF-e em PDF) | Meu Conversor",
        "descricao": "Recebeu o XML da nota fiscal no celular e ele não abre? Veja como transformar o XML em PDF (DANFE) pelo navegador, sem instalar aplicativos.",
        "h1": "Como abrir o XML de uma nota fiscal no celular",
        "resumo": "O XML costuma não abrir bem no celular. Veja como ler a nota convertendo o arquivo em PDF, direto pelo navegador.",
        "ferramenta": "xml-pdf",
        "secoes": [
            ("Por que o XML não abre direito no celular", [
                "O XML é o arquivo fiscal da nota, feito para sistemas, e não para leitura. Muitos celulares não têm um aplicativo padrão para ele, então o arquivo pode aparecer como texto cheio de códigos, pedir para escolher um aplicativo ou simplesmente não abrir.",
            ]),
            ("Como ver a nota no celular em 4 passos", [
                ["Salve o arquivo XML no aparelho. Se ele chegou por WhatsApp ou e-mail, use a opção de baixar ou salvar o anexo, para que ele fique na pasta de downloads ou de arquivos.", "Abra o navegador do celular e acesse a ferramenta XML para PDF do Meu Conversor.", "Toque na área de envio, escolha o arquivo XML salvo e toque em Converter para PDF.", "Abra o PDF baixado: ele é o DANFE, com o layout de nota fiscal, pronto para ler, imprimir ou encaminhar."],
            ]),
            ("Se for cupom fiscal (NFC-e)", [
                "O XML de uma compra no varejo costuma ser de NFC-e. Nesse caso, use a ferramenta de Cupom Fiscal do Meu Conversor, que gera o cupom em PDF no formato de bobina.",
            ]),
            ("Se você tiver vários XMLs", [
                "Para conferir itens e valores de várias notas, use a ferramenta XML para Excel: você envia os arquivos de uma vez e baixa uma única planilha. No celular, ela precisa ser aberta em um aplicativo de planilhas.",
            ]),
            ("Se o arquivo não for aceito", [
                ["Confira se o nome termina em .xml. Às vezes as notas chegam dentro de um arquivo compactado (.zip), que precisa ser extraído antes.", "Se o arquivo foi aberto dentro do aplicativo de mensagens, baixe-o antes de enviá-lo ao site.", "Se a ferramenta indicar erro, confirme se o XML é de NF-e (modelo 55) ou de NFC-e, porque cada uma tem sua ferramenta."],
            ]),
            ("Cuidados", [
                "Não edite nem renomeie o XML original, e guarde-o sempre: ele é o documento fiscal, enquanto o PDF serve para leitura. Desconfie de anexos de remetentes desconhecidos e confira a chave de acesso da nota no portal da SEFAZ.",
            ]),
        ],
        "faq": [
            ("Preciso instalar algum aplicativo para abrir XML no celular?", "Não. Basta converter o arquivo em PDF pelo navegador do celular."),
            ("O PDF gerado substitui o XML?", "Não. O XML é o documento fiscal. O PDF é uma representação para leitura e impressão."),
            ("Funciona em Android e iPhone?", "A ferramenta roda no navegador, então deve funcionar em qualquer celular com navegador atual. A forma de salvar o arquivo varia conforme o aparelho."),
        ],
    },
    "converter-varios-xml-nfe-excel": {
        "titulo": "Como converter vários XMLs de NF-e em uma planilha Excel | Meu Conversor",
        "descricao": "Passo a passo para juntar o XML de várias notas fiscais em uma única planilha Excel, com uma linha por item.",
        "h1": "Como converter vários XMLs de NF-e em uma única planilha Excel",
        "resumo": "Transforme dezenas de XMLs de notas fiscais em uma planilha para conferir itens, valores e impostos.",
        "ferramenta": "xml-excel",
        "secoes": [
            ("Quando faz sentido juntar os XMLs", [
                "No fechamento do mês, é comum receber dezenas de notas de entrada em XML. Abrir uma por uma para conferir itens, NCM, CFOP e impostos toma tempo e favorece erros de digitação. Uma única planilha permite filtrar, somar e comparar tudo de uma vez.",
            ]),
            ("Como converter vários XMLs em uma planilha", [
                ["Reúna os XMLs em uma pasta e, se puder, confira se todos são de notas autorizadas.", "Acesse a ferramenta XML para Excel do Meu Conversor.", "Selecione todos os arquivos de uma vez (até 200) e clique em Converter para Excel.", "Baixe a planilha: cada item de cada nota é uma linha, e a primeira coluna mostra de qual arquivo ele veio."],
            ]),
            ("O que fazer com a planilha", [
                "Use filtros e tabelas dinâmicas para totalizar valores por emitente, NCM, CFOP ou período. Confira os totais com o sistema da empresa antes de usá-los em qualquer apuração, porque a planilha é uma extração dos dados do XML e não substitui a escrituração.",
            ]),
            ("Arquivos com problema e notas repetidas", [
                "Se um arquivo não for um XML válido, ele é ignorado e listado na aba Avisos da planilha. Se a mesma nota for enviada duas vezes (mesma chave de acesso), só a primeira entra, para o total não ficar duplicado.",
            ]),
        ],
        "faq": [
            ("Há limite de arquivos?", "Sim: 200 XMLs por conversão e 100 MB no total."),
            ("A planilha substitui a escrituração fiscal?", "Não. Ela facilita a conferência, mas o documento fiscal continua sendo o XML. Em caso de dúvida, consulte seu contador."),
        ],
    },
    "xml-nfce-para-pdf": {
        "titulo": "Como gerar PDF do cupom fiscal NFC-e pelo XML | Meu Conversor",
        "descricao": "Aprenda a transformar o XML da NFC-e em cupom fiscal em PDF e a diferença entre NFC-e e NF-e.",
        "h1": "Como gerar o PDF do cupom fiscal (NFC-e) a partir do XML",
        "resumo": "Reimprima ou arquive um cupom fiscal a partir do XML da NFC-e.",
        "ferramenta": "nfce-pdf",
        "secoes": [
            ("NFC-e: o que é", [
                "A Nota Fiscal de Consumidor Eletrônica (NFC-e) é o cupom fiscal eletrônico usado em vendas ao consumidor final no varejo, como lojas, restaurantes e supermercados. Assim como a NF-e, o documento fiscal é o arquivo XML.",
            ]),
            ("Quando precisa do PDF", [
                ["Reimprimir um cupom que o cliente perdeu.", "Enviar uma cópia digital da venda ao cliente.", "Arquivar vendas em um formato fácil de consultar."],
            ]),
            ("Como gerar o cupom em PDF", [
                ["Acesse a ferramenta de Cupom Fiscal (NFC-e) do Meu Conversor.", "Envie o XML da NFC-e.", "Clique em Gerar Cupom em PDF e baixe o arquivo."],
            ]),
            ("NFC-e ou NF-e: qual ferramenta usar", [
                "Se o XML é de venda ao consumidor (NFC-e), use a ferramenta de cupom. Se é de uma NF-e (modelo 55), usada em operações entre empresas, use a ferramenta XML para PDF, que gera o DANFE.",
            ]),
        ],
        "faq": [
            ("O PDF do cupom tem validade fiscal?", "O documento fiscal é o XML. O PDF é uma representação para leitura, impressão e arquivo."),
            ("Posso converter vários cupons de uma vez?", "Hoje a conversão é de um arquivo por vez."),
        ],
    },
}
