# CDD 정기점검 · 메이커와 체커

화면 이동과 완료·승인 흐름을 분리했습니다. 화면과 조건은 논리명으로만 표시합니다.

## 1. 화면 이동

```mermaid
flowchart TB
  subgraph MAKER["메이커 · 조회 / 작성 / 완료 처리"]
    START(["정기점검 시작"]) --> LIST["정기점검 대상조회<br/>및 점검 결과등록"]
    LIST -->|"그리드의 이력 링크"| HISTORY["CDD 이력조회 팝업"]
    LIST --> RESULT["정기점검 결과등록"]
    RESULT -->|"이메일 발송 선택"| MAIL["정기점검·조기점검<br/>이메일 발송 화면"]
    LIST -->|"CDD 이행"| TYPE{"거래자 유형"}
    TYPE -->|"개인"| IND["개인 CDD 평가표"]
    TYPE -->|"법인"| CORP["법인 CDD 평가표"]
    IND --> IP["이행완료 · 점검완료"]
    CORP --> CP["이행완료 · 점검완료"]
  end

  subgraph CHECKER["체커 · 확인 / 승인"]
    REVIEW["승인 대상 확인"] --> APPROVE(["승인"])
  end

  IP -.-> HANDOFF["체커 인계 조건 확인 필요"]
  CP -.-> HANDOFF
  HANDOFF -.-> REVIEW

  classDef maker fill:#e8f2ff,stroke:#3768a4,color:#102848
  classDef complete fill:#e2f6ef,stroke:#23826e,color:#12483f
  classDef checker fill:#fff0dd,stroke:#a75b10,color:#562b06
  classDef side fill:#f0f2f5,stroke:#65738a,color:#263248
  class START,LIST,TYPE,IND,CORP maker
  class IP,CP complete
  class REVIEW,APPROVE checker
  class HISTORY,RESULT,MAIL,HANDOFF side
```

**읽는 법:** 개인·법인 평가표 모두 이행완료와 점검완료를 할 수 있습니다. 두 버튼을 같은 상자에 표시한 것은 선후관계가 없다는 뜻이 아니라 **순서를 아직 확인하지 않았다는 뜻**입니다. 이력조회와 이메일 발송은 승인 전 필수 단계로 보지 않았습니다. 체커에게 넘어가는 정확한 조건은 미확정입니다.

## 2. 완료·승인 상태 확인

```mermaid
flowchart LR
  FORM["평가표 작업"] --> IM["메이커: 이행완료 처리"]
  FORM --> RV["메이커: 점검완료 처리"]
  IM -.-> RULE{"승인 대상이 되는 조건<br/>확인 필요"}
  RV -.-> RULE
  RULE -.-> QUEUE["체커: 승인 대상 확인"]
  QUEUE --> OK["체커: 승인"]
  classDef maker fill:#e8f2ff,stroke:#3768a4,color:#102848
  classDef pending fill:#fff9da,stroke:#9b7114,color:#4f3709,stroke-dasharray:5 4
  classDef checker fill:#fff0dd,stroke:#a75b10,color:#562b06
  class FORM,IM,RV maker
  class RULE pending
  class QUEUE,OK checker
```

이 그림의 이름은 설명용이며 실제 DB 상태값이나 신규 버튼을 뜻하지 않습니다.

## 3. 승인 전후 검토 포인트

| 구분 | 확인할 내용 |
| --- | --- |
| 이행완료 | CDD 평가 작업의 완료 처리. 점검완료나 체커 승인을 대신하지 않음 |
| 점검완료 | 메이커의 점검 완료 처리. 체커 승인과 구분 |
| 승인 | 체커의 처리. 승인 대상 범위와 실제 상태 표시를 화면에서 확인 |
| 이메일 발송 | 결과등록 화면에서 선택하는 별도 화면 흐름. 승인 또는 완료의 필수 조건으로 가정하지 않음 |

## 4. 화면 검증 체크리스트

| 확인할 지점 | 확인 기준 |
| --- | --- |
| 개인·법인 분기 | 목록에서 선택한 건이 해당 평가표로 열리고 대상 정보가 일치하는지 확인 |
| 이력조회 팝업 | 올바른 건의 이력이 표시되며 조회만으로 완료 상태가 바뀌지 않는지 확인 |
| 메이커 두 버튼 | 개인·법인 각각 이행완료와 점검완료 버튼의 활성 조건, 필수값, 저장 후 표시 상태 확인 |
| 체커 인계 | 두 완료가 모두 필요한지, 특정 완료만 필요한지, 별도 요청 버튼이 있는지 확인 |
| 역할 구분 | 메이커의 완료 처리와 체커의 승인 버튼이 역할에 맞게 표시·제어되는지 확인 |
| 승인 결과 | 승인 성공 후 상태와 이력을 다시 조회해 메이커 완료 상태와 구분되는지 확인 |
| 예외·중복 | 처리 실패, 중복 클릭, 다른 사용자의 선처리에서 결과가 잘못 확정되지 않는지 확인 |
| 반려·재처리 | 실제 UI에서 제공하는지 먼저 확인한 뒤에만 흐름에 추가 |
