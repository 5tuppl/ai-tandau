@Entity
@Data
public class StudentProfile
{
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String name;
    
    @ElementCollection
    private Map<String, Integer> academicGrades; // e.g., "Math": 98
    
    @Convert(converter = StringListConverter.class)
    private List<String> interests;
    
    private String preferredLanguage; // "kk" or "ru"
}
