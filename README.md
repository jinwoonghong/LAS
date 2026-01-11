# LangGraph AI Research Agent 🕵️‍♂️📝

**LangGraph**를 활용하여 구축한 **멀티 에이전트 리서치 시스템**입니다.
이 프로젝트는 **무료 API(Google Gemini, DuckDuckGo)**만을 사용하여 누구나 쉽게 실행해볼 수 있도록 설계되었습니다.

## 🚀 주요 기능

이 에이전트 팀은 다음과 같은 흐름으로 자율적으로 협업합니다:

1.  **Researcher (리서치 요원)**
    *   사용자가 요청한 주제에 대해 **DuckDuckGo**를 사용하여 최신 웹 정보를 수집합니다.
2.  **Writer (전문 작가)**
    *   수집된 정보를 바탕으로 보고서 초안(Draft)을 작성합니다.
    *   Reviewer의 피드백이 있을 경우, 이를 반영하여 글을 다듬고 재작성합니다.
3.  **Reviewer (꼼꼼한 편집자)**
    *   Writer가 작성한 초안을 비판적으로 검토합니다.
    *   내용이 부족하거나 개선이 필요하면 **피드백(Feedback)**을 주어 Writer가 다시 쓰도록 요청합니다 (Human-in-the-loop 시뮬레이션).
    *   글이 충분히 훌륭하거나 수정 횟수 제한에 도달하면 최종 승인(Approve)합니다.
4.  **Final Output**
    *   최종 승인된 리포트는 콘솔에 출력되고, `final_report.md` 파일로 깔끔하게 저장됩니다.

## 🛠️ 기술 스택

*   **Framework**: [LangGraph](https://langchain-ai.github.io/langgraph/), LangChain
*   **LLM**: Google Gemini (`gemini-1.5-flash` or `gemini-3-flash`) - **무료 사용 가능**
*   **Search**: DuckDuckGo Search (`duckduckgo-search`) - **무료 & API Key 불필요**
*   **Language**: Python 3.9+

## 📦 설치 방법

1.  **리포지토리 클론**
    ```bash
    git clone https://github.com/jinwoonghong/LAS.git
    cd LAS
    ```

2.  **가상환경 생성 및 활성화 (권장)**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Max/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **의존성 패키지 설치**
    ```bash
    pip install -r requirements.txt
    ```

4.  **환경 변수 설정**
    *   `.env.example` 파일을 복사하여 `.env` 파일을 만듭니다.
    *   Google AI Studio에서 발급받은 API Key를 입력합니다.
    ```bash
    # .env 파일 내용
    GOOGLE_API_KEY=AIzaSy... (여기에 키 입력)
    ```

## ▶️ 실행 방법

터미널에서 `main.py`를 실행합니다. (Windows 환경의 경우 `PYTHONUTF8=1` 설정을 권장합니다)

```bash
# Windows Powershell
$env:PYTHONUTF8=1
python main.py
```

실행하면 에이전트들이 실시간으로 조사하고, 글을 쓰고, 서로 피드백을 주고받는 로그가 출력됩니다.
작업이 완료되면 `final_report.md` 파일이 생성됩니다.

## 📂 프로젝트 구조

*   `main.py`: 프로그램 진입점. 그래프(StateGraph) 정의 및 실행 로직이 있습니다.
*   `nodes.py`: 에이전트(Researcher, Writer, Reviewer)들의 실제 동작 함수가 구현되어 있습니다.
*   `state.py`: 에이전트 간에 공유하는 데이터 구조(`AgentState`)를 정의합니다.
*   `utils.py`: LLM 및 검색 도구 설정 파일입니다. (Mock 모드 설정 가능)
*   `requirements.txt`: 필요한 Python 라이브러리 목록입니다.

---
**License**: MIT
