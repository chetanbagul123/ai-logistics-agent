from models.llm import gemini_model, llama_model


def get_model(model_name: str):

    if model_name == "gemini":

        return gemini_model

    elif model_name == "llama":

        return llama_model

    else:

        raise ValueError("Invalid model")